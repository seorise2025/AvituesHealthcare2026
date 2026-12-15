#!/usr/bin/env bash
# Aviteus Healthcare: switch, list and roll back site releases on the server.
# Called by deploy.sh over SSH. Can also be run by hand on the instance:
#
#   sudo /opt/aviteus/deploy/ec2/release.sh activate live|staging < site.tar.gz
#   sudo /opt/aviteus/deploy/ec2/release.sh rollback live|staging
#   sudo /opt/aviteus/deploy/ec2/release.sh list
#   sudo /opt/aviteus/deploy/ec2/release.sh indexnow     (tell Bing and others the live pages changed)
#
# Each release is a new folder. The switch is one atomic symlink change, so visitors
# never see a half-uploaded site, and rollback takes a second.
set -euo pipefail

WEB=${AVITEUS_WEB:-/var/www/aviteus}
APEX=aviteushealthcare.co.uk
KEEP=5

die() { echo "REFUSED: $*" >&2; exit 1; }
refuse() { echo "REFUSED: $*" >&2; return 1; }

link_for() { [ "$1" = live ] && echo "$WEB/current" || echo "$WEB/staging"; }
host_for() { [ "$1" = live ] && echo "$APEX" || echo "staging.$APEX"; }

check_build() {
    local stage=$1 dir=$2
    [ -f "$dir/index.html" ] && [ -f "$dir/404.html" ] && [ -f "$dir/sitemap.xml" ] || { refuse "not a site build (index.html, 404.html or sitemap.xml missing)"; return 1; }
    if [ "$stage" = live ]; then
        # Guard against putting the staging (QA) build live: it is noindex and would drop the site from Google.
        grep -q 'content="noindex' "$dir/index.html" && { refuse "this build is noindex. Build with: python3 build.py --mode production"; return 1; }
        grep -qx 'Disallow: /' "$dir/robots.txt" && { refuse "robots.txt blocks all crawling. This is a staging build."; return 1; }
        grep -q 'STAGING PREVIEW' "$dir/index.html" && { refuse "this is a preview build"; return 1; }
        grep -q "<loc>https://$APEX/</loc>" "$dir/sitemap.xml" || { refuse "sitemap does not use https://$APEX"; return 1; }
    else
        grep -q 'content="noindex' "$dir/index.html" || { refuse "staging builds must be noindex. Build with: python3 build.py --mode production --qa"; return 1; }
    fi
    return 0
}

indexnow() {
    # Tell Bing (and the other IndexNow engines) the pages changed. Bing's index feeds Copilot
    # and is one of the sources behind ChatGPT search. Google ignores IndexNow; it reads the sitemap.
    local dir=$1 key urls
    [ -n "${AVITEUS_NO_INDEXNOW:-}" ] && { echo "  IndexNow skipped"; return 0; }
    key=$(indexnow_key "$dir")
    urls=$(grep -o '<loc>[^<]*</loc>' "$dir/sitemap.xml" | sed 's/<[^>]*>//g' | python3 -c 'import json,sys; print(json.dumps([l.strip() for l in sys.stdin if l.strip()]))')
    curl -s --max-time 10 -o /dev/null -w "  IndexNow: HTTP %{http_code}\n" -H 'Content-Type: application/json; charset=utf-8' \
        -d "{\"host\":\"$APEX\",\"key\":\"$key\",\"keyLocation\":\"https://$APEX/$key.txt\",\"urlList\":$urls}" \
        https://api.indexnow.org/indexnow || echo "  IndexNow ping failed (not a problem; the sitemap still works)"
}

# The IndexNow key file must sit in the site root so Bing can confirm the ping is ours.
indexnow_key() {
    local dir=$1 keyfile=/etc/aviteus/indexnow.key key
    [ -f "$keyfile" ] || { key=$(head -c 16 /dev/urandom | od -An -tx1 | tr -d ' \n'); echo "$key" > "$keyfile"; chmod 644 "$keyfile"; }
    key=$(cat "$keyfile")
    echo "$key" > "$dir/$key.txt"; chmod 644 "$dir/$key.txt"
    echo "$key"
}

cmd_activate() {
    local stage=$1 id new link host
    [ "$stage" = live ] || [ "$stage" = staging ] || die "stage must be live or staging"
    id="$stage-$(date +%Y%m%d-%H%M%S)"
    new="$WEB/releases/$id"
    local incoming="$WEB/releases/.incoming-$id"
    mkdir -p "$incoming"
    tar -xzf - -C "$incoming" --no-same-owner
    check_build "$stage" "$incoming" || { rm -rf "$incoming"; exit 1; }
    mv "$incoming" "$new"
    find "$new" -type d -exec chmod 755 {} + ; find "$new" -type f -exec chmod 644 {} +

    link=$(link_for "$stage"); host=$(host_for "$stage")
    ln -sfn "$new" "$link.tmp" && mv -Tf "$link.tmp" "$link"
    echo "  $stage now serves $id"

    if [ "$stage" = live ] && [ ! -e /etc/nginx/sites-enabled/aviteus-site.conf ]; then
        # First upload on a server that still runs the old site: nothing to check or announce yet.
        indexnow_key "$new" >/dev/null
        echo "  uploaded. The old site is still what visitors see. When ready: sudo setup.sh switch-live"
        prune "$stage"; return 0
    fi

    # Check the new release answers before calling it done; roll back if not.
    local code
    code=$(curl -s -k --noproxy '*' --max-time 10 -o /dev/null -w '%{http_code}' --resolve "$host:443:127.0.0.1" "https://$host/" -u "${SMOKE_AUTH:-x:x}" || true)
    if [ "$stage" = live ] && [ "$code" != 200 ] && [ "$code" != 000 ]; then
        echo "  home page answered $code. Rolling back."; cmd_rollback "$stage"; exit 1
    fi
    echo "  home page check: HTTP $code"
    if [ "$stage" = live ]; then indexnow "$new"; fi
    prune "$stage"
}

prune() {
    local stage=$1
    # Keep the newest $KEEP releases of this stage (and whatever is live).
    ls -1dt "$WEB/releases/$stage-"* 2>/dev/null | tail -n +$((KEEP + 1)) | while read -r old; do
        [ "$(readlink -f "$WEB/current")" = "$old" ] || [ "$(readlink -f "$WEB/staging")" = "$old" ] || rm -rf "$old"
    done
}

cmd_rollback() {
    local stage=$1 link prev
    link=$(link_for "$stage")
    prev=$(ls -1dt "$WEB/releases/$stage-"* 2>/dev/null | grep -vx "$(readlink -f "$link")" | head -1 || true)
    [ -n "$prev" ] || die "no earlier $stage release to go back to"
    ln -sfn "$prev" "$link.tmp" && mv -Tf "$link.tmp" "$link"
    echo "  $stage rolled back to $(basename "$prev")"
}

cmd_list() {
    for s in live staging; do echo "$s -> $(basename "$(readlink -f "$(link_for $s)")" 2>/dev/null)"; done
    ls -1dt "$WEB/releases/"*-2* 2>/dev/null | xargs -n1 basename
}

case "${1:-}" in
    activate) cmd_activate "${2:-}" ;;
    rollback) cmd_rollback "${2:-}" ;;
    list)     cmd_list ;;
    indexnow) indexnow "$(readlink -f "$WEB/current")" ;;
    *) sed -n '2,9p' "$0"; exit 1 ;;
esac
