#!/usr/bin/env bash
# Checks the things search engines and visitors depend on, against a running server.
#
#   deploy/ec2/smoke-test.sh live                  # https://aviteushealthcare.co.uk after launch
#   deploy/ec2/smoke-test.sh staging USER:PASS     # https://staging.aviteushealthcare.co.uk
#   SMOKE_IP=203.0.113.10 deploy/ec2/smoke-test.sh live   # before DNS points at EC2
#
# Exit code 0 = every check passed.
set -uo pipefail
MODE=${1:-live}
AUTH=${2:-}
APEX=aviteushealthcare.co.uk
HOST=$APEX; [ "$MODE" = staging ] && HOST=staging.$APEX
IP=${SMOKE_IP:-}
fails=0; passes=0

C=(curl -s --max-time 15 --noproxy '*')
[ -n "${SMOKE_INSECURE:-}" ] && C+=(-k)
if [ -n "$IP" ]; then
  for h in $APEX www.$APEX staging.$APEX; do C+=(--resolve "$h:443:$IP" --resolve "$h:80:$IP"); done
fi
A=(); [ -n "$AUTH" ] && A=(-u "$AUTH")

ok()   { passes=$((passes+1)); printf '  pass  %s\n' "$1"; }
bad()  { fails=$((fails+1));  printf '  FAIL  %s  (%s)\n' "$1" "$2"; }
code() { "${C[@]}" "${A[@]}" -o /dev/null -w '%{http_code}' "$@"; }
loc()  { "${C[@]}" "${A[@]}" -o /dev/null -w '%{http_code} %{redirect_url}' "$@"; }
hdrs() { "${C[@]}" "${A[@]}" -D - -o /dev/null "$@" | tr -d '\r' | tr 'A-Z' 'a-z'; }
expect_code()  { local got; got=$(code "$2"); [ "$got" = "$3" ] && ok "$1" || bad "$1" "got $got, want $3"; }
expect_redir() { local got; got=$(loc "$2"); [ "$got" = "301 $3" ] && ok "$1" || bad "$1" "got '$got', want '301 $3'"; }
expect_hdr()   { hdrs "${@:3}" "$2" | grep -q -- "$(echo "$1" | tr 'A-Z' 'a-z')" && ok "$2 sends $1" || bad "$2 sends $1" "missing"; }

B=https://$HOST
echo "Smoke test: $MODE ($B)${IP:+ via $IP}"

echo "Redirects (each one hop)"
if [ "$MODE" = live ]; then
  expect_redir "http to https"          "http://$APEX/jobs/?a=1"          "https://$APEX/jobs/?a=1"
  expect_redir "http www to https bare" "http://www.$APEX/about-us/"      "https://$APEX/about-us/"
  expect_redir "https www to bare"      "https://www.$APEX/contact-us/"   "https://$APEX/contact-us/"
fi
expect_redir "missing slash added"      "$B/about-us"                      "$B/about-us/"
expect_redir "query string kept"        "$B/hire-staff/nursing-staff?utm_source=t" "$B/hire-staff/nursing-staff/?utm_source=t"
expect_redir "/index.html to /"         "$B/index.html"                    "$B/"
expect_redir "folder index.html"        "$B/about-us/index.html"           "$B/about-us/"
expect_redir "old .html URL"            "$B/contact-us.html"               "$B/contact-us/"
expect_redir "old /clients URL"         "$B/clients"                       "$B/hire-staff/"

echo "Status codes"
for p in / /hire-staff/ /hire-staff/nursing-staff/ /sectors/care-homes/ /jobs/ /candidates/register/ /request-staff/ /contact-us/ /resources/ /about-us/; do
  expect_code "$p is 200" "$B$p" 200
done
expect_code "unknown page is a real 404" "$B/no-such-page/" 404
expect_code "folder URL is 404, not 403" "$B/assets/" 404
expect_code "hidden files blocked" "$B/.git/config" 404
expect_code "unknown API path is 404" "$B/api/nope" 404
expect_code "lead handler healthy" "$B/api/health" 200
for f in robots.txt sitemap.xml llms.txt favicon.ico favicon.svg apple-touch-icon.png images/logo.webp; do
  expect_code "/$f is 200" "$B/$f" 200
done

expect_redir "expired Cyber Essentials PDF" "$B/files/CyberEssentialsCertificate2025.pdf" "$B/compliance/"
expect_redir "expired Cyber Essentials PDF (old name)" "$B/files/Cyber%20Essentials%20Certificate.pdf" "$B/compliance/"

echo "Documents linked from the site (/files/)"
# Every PDF any page links to must open. A missing one is a dead link for visitors and Google.
pages=$("${C[@]}" "${A[@]}" "$B/sitemap.xml" | grep -oE '<loc>[^<]+</loc>' | sed -E "s#</?loc>##g; s#https://$APEX#$B#")
links=$(for p in $pages; do "${C[@]}" "${A[@]}" "$p"; done | grep -oE 'href="/files/[^"]+"' | sort -u | sed 's/^href="//; s/"$//; s/&amp;/\&/g')
[ -n "$links" ] || bad "found /files/ links" "none found in sitemap pages"
for f in $links; do expect_code "$f opens" "$B$f" 200; done

echo "Headers"
for h in "strict-transport-security: max-age=31536000" "x-content-type-options: nosniff" "content-security-policy:" "referrer-policy:" "cache-control: no-cache"; do
  expect_hdr "$h" "$B/"
done
expect_hdr "content-encoding: gzip" "$B/" -H "Accept-Encoding: gzip"
expect_hdr "cache-control: public, max-age=31536000, immutable" "$B/assets/css/styles.css"
expect_hdr "strict-transport-security" "$B/assets/css/styles.css"
expect_hdr "cache-control: no-store" "$B/thank-you/employer/"
expect_hdr "x-robots-tag: noindex" "$B/api/health"
expect_hdr "content-type: text/plain; charset=utf-8" "$B/llms.txt"

echo "Search engine signals"
home=$("${C[@]}" "${A[@]}" "$B/")
robots=$("${C[@]}" "${A[@]}" "$B/robots.txt")
echo "$home" | grep -q '<html lang="en-GB"' && ok "html lang is en-GB" || bad "html lang is en-GB" "missing"
echo "$home" | grep -q '<link rel="canonical" href="https://aviteushealthcare.co.uk/">' && ok "canonical is the bare https domain" || bad "canonical" "wrong or missing"
echo "$home" | grep -q '"@graph"' && ok "JSON-LD graph present in raw HTML" || bad "JSON-LD" "missing"
echo "$home" | grep -q '<h1' && ok "content is in the raw HTML" || bad "raw HTML content" "no h1"
if [ "$MODE" = live ]; then
  echo "$home"   | grep -q 'noindex' && bad "live home is indexable" "noindex found" || ok "live home is indexable"
  echo "$robots" | grep -qx 'Disallow: /' && bad "robots.txt allows crawling" "Disallow: / found" || ok "robots.txt allows crawling"
  echo "$robots" | grep -q "Sitemap: https://$APEX/sitemap.xml" && ok "robots.txt names the sitemap" || bad "robots.txt sitemap line" "missing"
  "${C[@]}" "$B/sitemap.xml" | grep -q "<loc>https://$APEX/</loc>" && ok "sitemap uses https bare-domain URLs" || bad "sitemap URLs" "wrong host"
else
  echo "$home"   | grep -q 'noindex' && ok "staging is noindex" || bad "staging is noindex" "indexable!"
  expect_hdr "x-robots-tag: noindex, nofollow" "$B/"
  [ -n "$AUTH" ] && { got=$("${C[@]}" -o /dev/null -w '%{http_code}' "$B/"); [ "$got" = 401 ] && ok "staging needs a password" || bad "staging password" "got $got without one"; }
fi

if [ -n "$IP" ]; then
  echo "Server hygiene"
  got=$(curl -s --noproxy '*' --max-time 5 -o /dev/null -w '%{http_code}' "http://$IP/")
  [ "$got" = 000 ] && ok "bare IP serves no site (no duplicate copy)" || bad "bare IP" "got $got"
fi

echo
echo "$passes passed, $fails failed"
[ "$fails" = 0 ]
