#!/usr/bin/env bash
# Aviteus Healthcare: build on your computer, upload to the EC2 server, switch over.
# Run from the repository root. Needs: python3, ssh, tar, and SSH access to the instance.
#
#   deploy/ec2/deploy.sh bootstrap ubuntu@SERVER   # first time only: copies code, runs setup.sh install
#   deploy/ec2/deploy.sh staging   ubuntu@SERVER   # QA build (noindex, password) to staging.aviteushealthcare.co.uk
#   deploy/ec2/deploy.sh live      ubuntu@SERVER   # production build to aviteushealthcare.co.uk
#   deploy/ec2/deploy.sh rollback-live ubuntu@SERVER
#
# SERVER is the Elastic IP or its DNS name. Add SSH options with SSH_OPTS, e.g.
#   SSH_OPTS="-i ~/.ssh/aviteus-ec2.pem" deploy/ec2/deploy.sh live ubuntu@18.130.0.10
set -euo pipefail

CMD=${1:-}; TARGET=${2:-}
[ -n "$CMD" ] && [ -n "$TARGET" ] || { sed -n '2,12p' "$0"; exit 1; }
cd "$(dirname "$0")/../.."
read -r -a EXTRA <<< "${SSH_OPTS:-}"
SSH=(ssh "${EXTRA[@]}" -o ServerAliveInterval=20 "$TARGET")

push_code() {
    echo "== Uploading server code and config to /opt/aviteus"
    tar --exclude='__pycache__' --exclude='*.env' -czf - server deploy |
        "${SSH[@]}" "sudo mkdir -p /opt/aviteus && sudo tar -xzf - -C /opt/aviteus --no-same-owner && sudo chmod +x /opt/aviteus/deploy/ec2/*.sh"
}

ship() {
    local stage=$1 dir=$2
    echo "== Uploading $dir to the $stage slot"
    tar -C "$dir" -czf - . | "${SSH[@]}" "sudo /opt/aviteus/deploy/ec2/release.sh activate $stage"
    # Keep nginx config in step with the repository, then restart the handler if it is running.
    "${SSH[@]}" "sudo install -m 644 /opt/aviteus/deploy/nginx/aviteus-http-context.conf /etc/nginx/conf.d/ && \
        sudo install -m 644 /opt/aviteus/deploy/nginx/snippets/aviteus-*.conf /etc/nginx/snippets/ && \
        for f in aviteus-http aviteus-site aviteus-staging; do sudo install -m 644 /opt/aviteus/deploy/nginx/\$f.conf /etc/nginx/sites-available/; done && \
        sudo nginx -t -q && sudo systemctl reload nginx && sudo systemctl try-restart aviteus-leads.service"
}

case "$CMD" in
    bootstrap)
        push_code
        "${SSH[@]}" "sudo /opt/aviteus/deploy/ec2/setup.sh install"
        ;;
    staging)
        python3 -m unittest discover -s tests -q
        python3 build.py --mode production --qa
        push_code; ship staging dist/qa
        echo "Check it: deploy/ec2/smoke-test.sh staging USER:PASS"
        ;;
    live)
        python3 -m unittest discover -s tests -q
        # Refuses to build while a launch blocker in src/claims.json is still open. That is deliberate.
        python3 build.py --mode production
        python3 tests/check_schema.py dist/production
        push_code; ship live dist/production
        echo "Check it: deploy/ec2/smoke-test.sh live"
        ;;
    rollback-live)    "${SSH[@]}" "sudo /opt/aviteus/deploy/ec2/release.sh rollback live" ;;
    rollback-staging) "${SSH[@]}" "sudo /opt/aviteus/deploy/ec2/release.sh rollback staging" ;;
    *) sed -n '2,12p' "$0"; exit 1 ;;
esac
