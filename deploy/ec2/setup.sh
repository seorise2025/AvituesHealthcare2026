#!/usr/bin/env bash
# Aviteus Healthcare: set up the new website on the EC2 server that already runs the old one
# (Ubuntu, nginx 1.24, also hosting register. and app. subdomains). Run on the server as root.
#
#   sudo setup.sh inspect              Read-only report: sites, certificates, ports, disk. Changes nothing.
#   sudo setup.sh install              Packages, folders, nginx snippets, services. The old site keeps running.
#   sudo setup.sh handler              Start the form handler (after filling /etc/aviteus/lead-handler.env)
#   sudo setup.sh test-forms EMAIL     Send one test through each form on this server and report delivery
#   sudo setup.sh switch-live          Swap the old site for the new one. Auto-restores if anything fails
#   sudo setup.sh switch-back          Put the old site back exactly as it was
#   sudo setup.sh status
#   Optional staging copy (needs a "staging" DNS record):
#   sudo setup.sh staging-password;  sudo CERT_EMAIL=... setup.sh cert-staging
#
# (setup.sh lives in /opt/aviteus/deploy/ec2/.) Safe to run again. No passwords or keys in here.
set -euo pipefail

APEX=aviteushealthcare.co.uk
STAGING=staging.$APEX
APP=/opt/aviteus
WEB=/var/www/aviteus
ENV_FILE=/etc/aviteus/lead-handler.env
BACKUPS=/etc/aviteus/nginx-backup
NGX=/etc/nginx
INV="python3 $APP/deploy/ec2/nginx_inventory.py"
CERT=/etc/letsencrypt/live/$APEX/fullchain.pem

need_root() { [ "$(id -u)" = 0 ] || { echo "Run with sudo."; exit 1; }; }
say()  { printf '\n== %s\n' "$*"; }
warn() { printf '  ! %s\n' "$*"; }

nginx_ok() { nginx -t 2>&1 | grep -q 'test is successful'; }

# Other enabled configs (not ours) that claim default_server.
others_default() { nginx -T 2>/dev/null | $INV --json | python3 -c '
import json,sys,re
print("\n".join(sorted({s["file"] for s in json.load(sys.stdin) if s["default_server"] and not re.search(r"/aviteus-[a-z-]+\.conf$", s["file"] or "")})))'; }

install_nginx_files() {
    install -m 644 $APP/deploy/nginx/aviteus-http-context.conf $NGX/conf.d/aviteus-http-context.conf
    install -m 644 $APP/deploy/nginx/snippets/aviteus-*.conf $NGX/snippets/
    for f in aviteus-http aviteus-site aviteus-staging aviteus-catchall; do
        install -m 644 $APP/deploy/nginx/$f.conf $NGX/sites-available/$f.conf
    done
}

maybe_enable_catchall() {
    if [ -z "$(others_default)" ]; then
        ln -sf $NGX/sites-available/aviteus-catchall.conf $NGX/sites-enabled/aviteus-catchall.conf
        nginx_ok || { rm -f $NGX/sites-enabled/aviteus-catchall.conf; warn "catch-all not enabled (nginx test failed)"; }
    else
        warn "Catch-all not enabled: another site already uses default_server: $(others_default | tr '\n' ' ')"
        warn "That site answers requests for the bare IP. Harmless if it is not a copy of the main site."
    fi
}

# --------------------------------------------------------------------------- inspect
cmd_inspect() {
    say "Server"
    . /etc/os-release; echo "  $PRETTY_NAME, $(nginx -v 2>&1), python $(python3 -V 2>&1 | cut -d' ' -f2)"
    echo "  Disk free on /: $(df -h / | awk 'NR==2{print $4}'), memory free: $(free -m | awk '/Mem/{print $7}') MB"
    say "Websites nginx serves now"
    nginx -T 2>/dev/null | $INV | sed 's/^/  /'
    say "Config files serving $APEX (switch-live will turn these off, keeping a backup)"
    if files=$(nginx -T 2>/dev/null | $INV --serving $APEX www.$APEX 2>/tmp/aviteus-mixed); then
        echo "${files:-(none)}" | sed 's/^/  /'
    else
        echo "$files" | sed 's/^/  /'; sed 's/^/  ! /' /tmp/aviteus-mixed
        warn "One file serves $APEX AND other sites. Split the other sites into their own file before switch-live."
    fi
    old_root=$(nginx -T 2>/dev/null | $INV --root-of $APEX || true)
    echo "  Old site folder: ${old_root:-unknown}"
    [ -n "$old_root" ] && [ -d "$old_root/files" ] && echo "  Old /files/: $(ls "$old_root/files" | wc -l) files (copied to the new site at switch-live)"
    say "Certificates"
    certbot certificates 2>/dev/null | grep -E 'Certificate Name|Domains|Expiry' | sed 's/^ */  /' || warn "certbot not found"
    [ -f /etc/letsencrypt/renewal/$APEX.conf ] && grep -E '^(authenticator|installer|webroot_path)' /etc/letsencrypt/renewal/$APEX.conf | sed 's/^/  renewal: /'
    say "Ports in use"
    ss -ltnpH 2>/dev/null | awk '{split($6,a,"\""); print "  "$4"  "a[2]}' | sort -u
    if ss -ltn | grep -q ':8081 '; then
        ss -ltnp | grep ':8081 ' | grep -q python3 && echo "  8081 is the Aviteus form handler" || warn "Port 8081 is used by another program. The form handler needs it."
    fi
    say "Other default_server claims"
    d=$(others_default); echo "  ${d:-none (the catch-all can be enabled)}"
    say "New site"
    for s in current staging; do printf '  %-8s -> %s\n' $s "$(readlink -f $WEB/$s 2>/dev/null || echo 'not set up')"; done
    systemctl is-active --quiet aviteus-leads 2>/dev/null && echo "  form handler: running" || echo "  form handler: not running"
    echo; echo "Inspect changed nothing."
}

# --------------------------------------------------------------------------- install
cmd_install() {
    say "Packages"
    export DEBIAN_FRONTEND=noninteractive
    apt-get update -q
    apt-get install -y -q nginx certbot python3 apache2-utils rsync unattended-upgrades sqlite3 curl

    say "Users and folders"
    id aviteus >/dev/null 2>&1 || useradd --system --home /var/lib/aviteus --shell /usr/sbin/nologin aviteus
    install -d -m 755 $WEB $WEB/releases $WEB/shared $WEB/shared/files /var/www/letsencrypt
    install -d -m 750 -o aviteus -g aviteus /var/lib/aviteus
    install -d -m 750 /etc/aviteus $BACKUPS
    if [ ! -f "$ENV_FILE" ]; then
        install -m 600 $APP/server/lead-handler.env.example "$ENV_FILE"
        echo "  Created $ENV_FILE from the example. Fill it in before 'setup.sh handler'."
    fi
    if [ ! -e $WEB/current ]; then
        install -d $WEB/releases/empty
        echo '<!doctype html><title>Aviteus Healthcare</title><p>Site coming soon.</p>' > $WEB/releases/empty/index.html
        cp $WEB/releases/empty/index.html $WEB/releases/empty/404.html
        ln -sfn $WEB/releases/empty $WEB/current
        [ -e $WEB/staging ] || ln -sfn $WEB/releases/empty $WEB/staging
    fi

    say "nginx: shared snippets only. The old site and the subdomains are not touched."
    install_nginx_files
    # Only Ubuntu's untouched welcome page is removed, never a real site.
    if [ -f $NGX/sites-enabled/default ] && grep -q 'root /var/www/html' $NGX/sites-enabled/default \
       && ! grep -q "$APEX" $NGX/sites-enabled/default; then
        mv $NGX/sites-enabled/default "$BACKUPS/ubuntu-default.$(date +%s)"; echo "  removed Ubuntu's sample site"
    fi
    nginx_ok || { nginx -t; rm -f $NGX/conf.d/aviteus-http-context.conf; echo "nginx test failed; nothing enabled."; exit 1; }
    systemctl reload nginx

    say "Log retention: 30 days (matches the privacy notice)"
    sed -i 's/^\s*rotate .*/\trotate 30/' /etc/logrotate.d/nginx

    say "Certificate renewals reload nginx"
    install -d /etc/letsencrypt/renewal-hooks/deploy
    printf '#!/bin/sh\nsystemctl reload nginx\n' > /etc/letsencrypt/renewal-hooks/deploy/reload-nginx.sh
    chmod 755 /etc/letsencrypt/renewal-hooks/deploy/reload-nginx.sh

    say "Form handler services (started by 'setup.sh handler')"
    install -m 644 $APP/deploy/aviteus-leads.service $APP/deploy/aviteus-leads-maintenance.service \
        $APP/deploy/aviteus-leads-maintenance.timer /etc/systemd/system/
    systemctl daemon-reload

    say "Automatic security updates"
    printf 'APT::Periodic::Update-Package-Lists "1";\nAPT::Periodic::Unattended-Upgrade "1";\n' > /etc/apt/apt.conf.d/20auto-upgrades

    say "Done. The live site has not changed. Next: fill in $ENV_FILE, then 'setup.sh handler'."
}

# --------------------------------------------------------------------------- forms
cmd_handler() {
    if grep -qE '@example\.|smtp\.example\.com' "$ENV_FILE"; then
        echo "$ENV_FILE still has example values. Fill it in first (docs/15-aws-ec2-launch.md, step 3)."; exit 1
    fi
    if ss -ltnp | grep ':8081 ' | grep -vq python3; then
        echo "Port 8081 is used by another program. Stop it or tell the developer before starting the handler."; exit 1
    fi
    chmod 600 "$ENV_FILE"; chown root:root "$ENV_FILE"
    systemctl enable --now aviteus-leads.service aviteus-leads-maintenance.timer
    systemctl restart aviteus-leads.service
    sleep 1
    echo "  Form enquiries go to:"
    grep -E '^LEAD_TO_(EMPLOYER|CANDIDATE|GENERAL)=' "$ENV_FILE" | sed 's/^LEAD_TO_EMPLOYER=/    staff requests:  /; s/^LEAD_TO_CANDIDATE=/    registrations:   /; s/^LEAD_TO_GENERAL=/    contact form:    /'
    curl -sf --max-time 5 http://127.0.0.1:8081/api/health >/dev/null && echo "  form handler is running" \
        || { journalctl -u aviteus-leads -n 20 --no-pager; exit 1; }
}

cmd_test_forms() { python3 $APP/deploy/ec2/test_forms.py "${1:?Usage: setup.sh test-forms you@example.co.uk}"; }

# --------------------------------------------------------------------------- switch
cmd_switch_live() {
    local cur ts dir files old_root
    cur=$(readlink -f $WEB/current)
    case "$(basename "$cur")" in live-*) ;; *) echo "No live release uploaded yet. Run on your computer: deploy/ec2/deploy.sh live ubuntu@SERVER"; exit 1;; esac
    [ -f "$CERT" ] || { echo "No certificate at $CERT. Run 'setup.sh inspect' to see which certificate the old site uses."; exit 1; }
    openssl x509 -in "$CERT" -noout -ext subjectAltName | grep -q "www.$APEX" || { echo "The certificate does not cover www.$APEX."; exit 1; }
    systemctl is-active --quiet aviteus-leads || warn "The form handler is not running. Forms will fail until 'setup.sh handler'."

    say "Finding the old site's config"
    if ! files=$(nginx -T 2>/dev/null | $INV --serving $APEX www.$APEX); then
        echo "$files"; echo "A config file serves $APEX and other sites together. Split it first (see 'setup.sh inspect')."; exit 1
    fi
    old_root=$(nginx -T 2>/dev/null | $INV --root-of $APEX || true)

    say "Copying the old /files/ folder (PDFs) into the new site"
    if [ -n "$old_root" ] && [ -d "$old_root/files" ]; then
        cp -r --update=none "$old_root/files/." $WEB/shared/files/ && echo "  $(ls $WEB/shared/files | wc -l) files in $WEB/shared/files"
    else
        warn "Old /files/ folder not found. Copy the PDFs to $WEB/shared/files/ by hand."
    fi
    for f in $(grep -rhoE 'href="/files/[^"]+"' "$cur" | sort -u | sed 's/href="\/files\///; s/"$//'); do
        f=$(python3 -c 'import sys,html,urllib.parse;print(urllib.parse.unquote(html.unescape(sys.argv[1])))' "$f")
        [ -f "$WEB/shared/files/$f" ] || warn "The new site links to /files/$f but it is not on the server. Upload it."
    done

    say "Switching"
    ts=$(date +%Y%m%d-%H%M%S); dir=$BACKUPS/$ts; mkdir -p "$dir"; : > "$dir/manifest"
    for f in $files; do
        [ -e "$f" ] || [ -L "$f" ] || continue
        mv "$f" "$dir/$(echo "$f" | tr '/' '_')"
        echo "$f" >> "$dir/manifest"; echo "  turned off: $f (saved in $dir)"
    done
    ln -sf $NGX/sites-available/aviteus-site.conf $NGX/sites-enabled/aviteus-site.conf
    ln -sf $NGX/sites-available/aviteus-http.conf $NGX/sites-enabled/aviteus-http.conf
    if ! nginx_ok; then
        nginx -t || true; echo "nginx test failed. Restoring the old site."; restore "$dir"; exit 1
    fi
    systemctl reload nginx
    maybe_enable_catchall && systemctl reload nginx

    sleep 1
    code=$(curl -s -o /dev/null -w '%{http_code}' --max-time 10 --resolve "$APEX:443:127.0.0.1" "https://$APEX/" || true)
    if [ "$code" != 200 ]; then
        echo "The new home page answered $code. Restoring the old site."; restore "$dir"; exit 1
    fi
    echo "  new site is live (home page 200). Old config saved in $dir"

    # Renew through the new port-80 block from now on, instead of editing nginx config.
    if [ -f /etc/letsencrypt/renewal/$APEX.conf ] && ! grep -q '^authenticator = webroot' /etc/letsencrypt/renewal/$APEX.conf; then
        certbot reconfigure --cert-name $APEX --webroot -w /var/www/letsencrypt -n >/dev/null 2>&1 \
            && echo "  certificate renewal now uses the webroot (no config edits)" \
            || warn "Could not test renewal over port 80. Check that the security group allows port 80, then run: certbot renew --dry-run"
    fi
    $APP/deploy/ec2/release.sh indexnow || true
    say "Next, on your computer: deploy/ec2/smoke-test.sh live"
}

restore() {
    local dir=$1 f
    rm -f $NGX/sites-enabled/aviteus-site.conf $NGX/sites-enabled/aviteus-catchall.conf
    while read -r f; do mv "$dir/$(echo "$f" | tr '/' '_')" "$f"; echo "  restored $f"; done < "$dir/manifest"
    mv "$dir" "$dir.restored"
    nginx -t && systemctl reload nginx
}

cmd_switch_back() {
    local dir; dir=$(ls -1dt "$BACKUPS"/2*[0-9] 2>/dev/null | head -1 || true)
    [ -n "$dir" ] && [ -s "$dir/manifest" ] || { echo "No saved old-site config found in $BACKUPS."; exit 1; }
    say "Putting back the old site from $dir"
    restore "$dir"
    echo "  Old site is live again. The new site is still on disk; run switch-live to return to it."
}

# --------------------------------------------------------------------------- staging (optional)
cmd_staging_password() {
    read -r -p "Staging username: " u
    htpasswd -B -c $NGX/aviteus-staging.htpasswd "$u"
    chmod 640 $NGX/aviteus-staging.htpasswd; chgrp www-data $NGX/aviteus-staging.htpasswd
}

cmd_cert_staging() {
    : "${CERT_EMAIL:?Set CERT_EMAIL to the address that should get certificate expiry warnings}"
    [ -f $NGX/aviteus-staging.htpasswd ] || { echo "Run 'setup.sh staging-password' first."; exit 1; }
    ln -sf $NGX/sites-available/aviteus-http.conf $NGX/sites-enabled/aviteus-http.conf
    nginx_ok && systemctl reload nginx
    certbot certonly --webroot -w /var/www/letsencrypt -d $STAGING --cert-name $STAGING \
        --email "$CERT_EMAIL" --agree-tos --no-eff-email -n --keep-until-expiring
    ln -sf $NGX/sites-available/aviteus-staging.conf $NGX/sites-enabled/aviteus-staging.conf
    nginx_ok && systemctl reload nginx
    echo "  https://$STAGING is ready."
}

cmd_status() {
    systemctl --no-pager --lines=0 status nginx aviteus-leads aviteus-leads-maintenance.timer || true
    echo; ls -l $WEB/current $WEB/staging 2>/dev/null || true
    echo; certbot certificates 2>/dev/null | grep -E 'Certificate Name|Domains|Expiry' || true
}

need_root
case "${1:-}" in
    inspect)          cmd_inspect ;;
    install)          cmd_install ;;
    handler)          cmd_handler ;;
    test-forms)       cmd_test_forms "${2:-}" ;;
    switch-live)      cmd_switch_live ;;
    switch-back)      cmd_switch_back ;;
    staging-password) cmd_staging_password ;;
    cert-staging)     cmd_cert_staging ;;
    status)           cmd_status ;;
    sync-nginx)       install_nginx_files; nginx -t -q && systemctl reload nginx; systemctl try-restart aviteus-leads.service ;;
    *) sed -n '2,17p' "$0"; exit 1 ;;
esac
