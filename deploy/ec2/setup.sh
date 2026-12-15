#!/usr/bin/env bash
# Aviteus Healthcare: one-time server setup on AWS EC2 (Ubuntu Server 24.04 LTS).
# Run on the instance, as root, from /opt/aviteus (deploy.sh bootstrap copies it there).
#
#   sudo /opt/aviteus/deploy/ec2/setup.sh install            # packages, users, folders, nginx (HTTP only), services
#   sudo /opt/aviteus/deploy/ec2/setup.sh staging-password   # set the staging username and password
#   sudo CERT_EMAIL=you@example.co.uk /opt/aviteus/deploy/ec2/setup.sh cert staging
#   sudo CERT_EMAIL=you@example.co.uk /opt/aviteus/deploy/ec2/setup.sh cert live   # only after DNS points here
#   sudo /opt/aviteus/deploy/ec2/setup.sh handler             # start the form handler once the env file is filled in
#   sudo /opt/aviteus/deploy/ec2/setup.sh status
#
# Safe to run again. Nothing here contains a password, key or token.
set -euo pipefail

APEX=aviteushealthcare.co.uk
STAGING=staging.$APEX
APP=/opt/aviteus
WEB=/var/www/aviteus
ENV_FILE=/etc/aviteus/lead-handler.env
NGX=/etc/nginx

need_root() { [ "$(id -u)" = 0 ] || { echo "Run with sudo."; exit 1; }; }
say() { printf '\n== %s\n' "$*"; }

reload_nginx() { nginx -t && systemctl reload nginx; }

install_nginx_files() {
    install -m 644 $APP/deploy/nginx/aviteus-http-context.conf $NGX/conf.d/aviteus-http-context.conf
    install -m 644 $APP/deploy/nginx/snippets/aviteus-*.conf $NGX/snippets/
    for f in aviteus-http aviteus-site aviteus-staging; do
        install -m 644 $APP/deploy/nginx/$f.conf $NGX/sites-available/$f.conf
    done
}

cmd_install() {
    say "Packages"
    export DEBIAN_FRONTEND=noninteractive
    apt-get update -q
    apt-get install -y -q nginx certbot python3 apache2-utils rsync unattended-upgrades sqlite3 curl
    timedatectl set-timezone Europe/London || true

    say "Users and folders"
    id aviteus >/dev/null 2>&1 || useradd --system --home /var/lib/aviteus --shell /usr/sbin/nologin aviteus
    install -d -m 755 $WEB $WEB/releases $WEB/shared $WEB/shared/files /var/www/letsencrypt
    install -d -m 750 -o aviteus -g aviteus /var/lib/aviteus
    install -d -m 750 /etc/aviteus
    if [ ! -f "$ENV_FILE" ]; then
        install -m 600 $APP/server/lead-handler.env.example "$ENV_FILE"
        echo "Created $ENV_FILE from the example. Fill in the real values before 'setup.sh handler'."
    fi

    say "nginx (HTTP only until certificates exist)"
    install_nginx_files
    rm -f $NGX/sites-enabled/default
    ln -sf $NGX/sites-available/aviteus-http.conf $NGX/sites-enabled/aviteus-http.conf
    # A placeholder so nginx starts before the first release.
    for s in current staging; do
        if [ ! -e "$WEB/$s" ]; then
            install -d $WEB/releases/empty
            echo '<!doctype html><title>Aviteus Healthcare</title><p>Site coming soon.</p>' > $WEB/releases/empty/index.html
            cp $WEB/releases/empty/index.html $WEB/releases/empty/404.html
            ln -sfn $WEB/releases/empty $WEB/$s
        fi
    done
    systemctl enable --now nginx
    reload_nginx

    say "Log retention: 30 days (must match the privacy notice)"
    sed -i 's/^\s*rotate .*/\trotate 30/' /etc/logrotate.d/nginx

    say "Certificate renewals reload nginx"
    install -d /etc/letsencrypt/renewal-hooks/deploy
    printf '#!/bin/sh\nsystemctl reload nginx\n' > /etc/letsencrypt/renewal-hooks/deploy/reload-nginx.sh
    chmod 755 /etc/letsencrypt/renewal-hooks/deploy/reload-nginx.sh

    say "Form handler services (installed, started later by 'setup.sh handler')"
    install -m 644 $APP/deploy/aviteus-leads.service $APP/deploy/aviteus-leads-maintenance.service \
        $APP/deploy/aviteus-leads-maintenance.timer /etc/systemd/system/
    systemctl daemon-reload

    say "Automatic security updates"
    printf 'APT::Periodic::Update-Package-Lists "1";\nAPT::Periodic::Unattended-Upgrade "1";\n' > /etc/apt/apt.conf.d/20auto-upgrades

    say "Done. Next: setup.sh staging-password, then setup.sh cert staging"
}

cmd_staging_password() {
    read -r -p "Staging username: " u
    htpasswd -B -c $NGX/aviteus-staging.htpasswd "$u"
    chmod 640 $NGX/aviteus-staging.htpasswd; chgrp www-data $NGX/aviteus-staging.htpasswd
}

cmd_cert() {
    local which=${1:-}
    : "${CERT_EMAIL:?Set CERT_EMAIL to the address that should get certificate expiry warnings}"
    case "$which" in
        staging) names=(-d "$STAGING"); conf=aviteus-staging; lineage=$STAGING
                 [ -f $NGX/aviteus-staging.htpasswd ] || { echo "Run 'setup.sh staging-password' first."; exit 1; } ;;
        live)    names=(-d "$APEX" -d "www.$APEX"); conf=aviteus-site; lineage=$APEX ;;
        *) echo "Usage: setup.sh cert staging|live"; exit 1 ;;
    esac
    say "Checking DNS points at this server"
    mine=$(curl -s --max-time 5 https://checkip.amazonaws.com || true)
    for n in "${names[@]}"; do
        [ "$n" = -d ] && continue
        seen=$(getent ahostsv4 "$n" | awk 'NR==1{print $1}')
        echo "  $n -> ${seen:-nothing} (this server: ${mine:-unknown})"
        [ -n "$mine" ] && [ "$seen" != "$mine" ] && { echo "DNS for $n does not point here yet. Wait for it, then run again."; exit 1; }
    done
    say "Requesting certificate from Let's Encrypt"
    certbot certonly --webroot -w /var/www/letsencrypt "${names[@]}" --cert-name "$lineage" \
        --email "$CERT_EMAIL" --agree-tos --no-eff-email -n --keep-until-expiring
    install_nginx_files
    ln -sf $NGX/sites-available/$conf.conf $NGX/sites-enabled/$conf.conf
    reload_nginx
    say "HTTPS is on for ${names[*]//-d /}"
}

cmd_handler() {
    if grep -qE '@example\.|smtp\.example\.com' "$ENV_FILE"; then
        echo "$ENV_FILE still has example values. Fill it in first (see docs/15-aws-ec2-launch.md, step 6)."; exit 1
    fi
    chmod 600 "$ENV_FILE"; chown root:root "$ENV_FILE"
    systemctl enable --now aviteus-leads.service aviteus-leads-maintenance.timer
    sleep 1
    curl -sf --max-time 5 http://127.0.0.1:8081/api/health && echo "  form handler is running"
}

cmd_status() {
    systemctl --no-pager --lines=0 status nginx aviteus-leads aviteus-leads-maintenance.timer || true
    echo; ls -l $WEB/current $WEB/staging 2>/dev/null || true
    echo; certbot certificates 2>/dev/null | grep -E 'Certificate Name|Domains|Expiry' || true
}

need_root
case "${1:-}" in
    install)          cmd_install ;;
    staging-password) cmd_staging_password ;;
    cert)             cmd_cert "${2:-}" ;;
    handler)          cmd_handler ;;
    status)           cmd_status ;;
    *) sed -n '2,13p' "$0"; exit 1 ;;
esac
