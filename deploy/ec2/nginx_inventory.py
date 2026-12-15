#!/usr/bin/env python3
"""
List every nginx server block on this machine, from `nginx -T` output.

    sudo nginx -T 2>/dev/null | python3 nginx_inventory.py            # table
    sudo nginx -T 2>/dev/null | python3 nginx_inventory.py --json     # for scripts
    ... | python3 nginx_inventory.py --serving aviteushealthcare.co.uk www.aviteushealthcare.co.uk
        prints the config files (not ours) that serve those names, one per line, and
        exits 3 if any of those files also serves other sites (so it cannot be switched off safely).

Read-only. Used by setup.sh inspect and setup.sh switch-live.
"""
import json
import re
import sys

OURS = re.compile(r"/aviteus-[a-z-]+\.conf$")
# Only site files may be switched off. Never nginx.conf or anything outside these folders.
SWITCHABLE = re.compile(r"^/etc/nginx/(sites-enabled|conf\.d)/[^/]+$")


def parse(text):
    """Return one dict per server block: file, listen, server_name, root, proxy_pass, default_server."""
    servers, stack, block, cur_file = [], [], None, None
    for raw in text.splitlines():
        m = re.match(r"# configuration file (.+):$", raw)
        if m:
            cur_file, stack, block = m.group(1), [], None
            continue
        line = raw.split("#", 1)[0]
        for tok in re.findall(r"[^{};]+[{;]|[{}]", line):
            tok = tok.strip()
            if tok.endswith("{"):
                head = tok[:-1].split()
                name = head[0] if head else ""
                if name == "server" and "server" not in stack and "upstream" not in stack and "stream" not in stack:
                    block = {"file": cur_file, "listen": [], "server_name": [], "root": None,
                             "proxy_pass": False, "ssl_certificate": None, "default_server": False}
                    servers.append(block)
                stack.append(name)
            elif tok == "}":
                if stack and stack.pop() == "server":
                    block = None
            elif block is not None:
                words = tok.rstrip(";").split()
                if not words:
                    continue
                key, args = words[0], words[1:]
                if key == "proxy_pass":
                    block["proxy_pass"] = True
                if stack[-1] != "server":
                    continue
                if key == "listen":
                    block["listen"].append(" ".join(args))
                    block["default_server"] |= "default_server" in args
                elif key == "server_name":
                    block["server_name"] += args
                elif key == "root" and args:
                    block["root"] = args[0]
                elif key == "ssl_certificate" and args:
                    block["ssl_certificate"] = args[0]
    return servers


def main():
    servers = parse(sys.stdin.read())
    args = sys.argv[1:]
    if args and args[0] == "--json":
        print(json.dumps(servers, indent=2))
        return 0
    if args and args[0] == "--serving":
        wanted = set(args[1:])
        files = sorted({s["file"] for s in servers if wanted & set(s["server_name"]) and not OURS.search(s["file"] or "")})
        mixed = 0
        for f in files:
            others = sorted({n for s in servers if s["file"] == f for n in s["server_name"]} - wanted - {"_"})
            if others:
                print(f"MIXED {f} also serves: {' '.join(others)}", file=sys.stderr)
                mixed = 1
            elif not SWITCHABLE.match(f or ""):
                print(f"LOCKED {f} is not a site file in sites-enabled or conf.d; edit it by hand", file=sys.stderr)
                mixed = 1
            print(f)
        return 3 if mixed else 0
    if args and args[0] == "--root-of":
        for s in servers:
            if args[1] in s["server_name"] and s["root"] and not OURS.search(s["file"] or ""):
                print(s["root"])
                return 0
        return 1
    print(f"{'FILE':52} {'NAMES':48} {'LISTEN':28} KIND")
    for s in servers:
        kind = "app (proxy)" if s["proxy_pass"] else ("files: " + (s["root"] or "-"))
        if s["default_server"]:
            kind += "  [default_server]"
        print(f"{(s['file'] or '?')[-52:]:52} {' '.join(s['server_name'])[:48]:48} {', '.join(s['listen'])[:28]:28} {kind}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
