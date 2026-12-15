#!/usr/bin/env python3
"""
Send one test enquiry through each website form on THIS server, then report whether
each one reached the business inbox and the visitor confirmation was sent.

    sudo python3 /opt/aviteus/deploy/ec2/test_forms.py you@aviteushealthcare.co.uk

The address you give receives the visitor confirmations, so you can see them too.
The business copies go to the inboxes set in /etc/aviteus/lead-handler.env.
Every test is labelled "WEBSITE TEST, please ignore". This is the evidence for the
launch blocker "lead-routing" (live form delivery tested on the production server).
"""
import json
import os
import sqlite3
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

ENV_FILE = os.environ.get("AVITEUS_ENV", "/etc/aviteus/lead-handler.env")


def read_env(path):
    env = {}
    for line in open(path, encoding="utf-8"):
        line = line.split("#", 1)[0].strip()
        if "=" in line:
            k, v = line.split("=", 1)
            env[k.strip()] = v.strip()
    return env


def main():
    if len(sys.argv) != 2 or "@" not in sys.argv[1]:
        sys.exit(__doc__)
    me = sys.argv[1]
    env = read_env(ENV_FILE)
    port = env.get("LISTEN_PORT", "8081")
    origin = env.get("SITE_URL", "https://aviteushealthcare.co.uk")
    db_path = env.get("LEAD_DB_PATH", "/var/lib/aviteus/leads.db")
    started_ms = str(int((time.time() - 30) * 1000))
    label = "WEBSITE TEST, please ignore"
    tests = {
        "employer": {"urgency": "temporary", "name": label, "organisation": "Aviteus website check",
                     "phone": "020 3488 8172", "email": me, "postcode": "HA3 8DD", "roles": "HCA",
                     "notes": "Automatic test of the staff request form on the live server."},
        "candidate": {"role": "HCA", "name": label, "phone": "020 3488 8172", "email": me, "postcode": "HA3 8DD",
                      "experience": "1 to 3 years", "right_to_work": "Yes",
                      "notes": "Automatic test of the registration form on the live server."},
        "general": {"name": label, "email": me, "topic": "Other",
                    "message": "Automatic test of the contact form on the live server."},
    }
    refs = {}
    for form, fields in tests.items():
        body = urllib.parse.urlencode({"lead_type": form, "form_ts": started_ms, "website": "",
                                       "page_url": origin + "/", **fields}).encode()
        req = urllib.request.Request(f"http://127.0.0.1:{port}/api/enquiry", data=body, method="POST", headers={
            "Content-Type": "application/x-www-form-urlencoded", "Accept": "application/json",
            "Origin": origin, "X-Real-IP": f"127.0.0.{len(refs) + 10}"})
        try:
            with urllib.request.urlopen(req, timeout=15) as r:
                out = json.loads(r.read())
        except urllib.error.HTTPError as e:
            out = {"ok": False, "error": f"HTTP {e.code}: {e.read()[:200].decode(errors='replace')}"}
        except OSError as e:
            sys.exit(f"The form handler is not answering on port {port}: {e}. Run: sudo setup.sh handler")
        if not out.get("ok"):
            print(f"  FAIL  {form}: {out}")
            continue
        refs[form] = out["ref"]
        print(f"  sent  {form:9} reference {out['ref']}")

    print("\nWaiting 20 seconds for delivery...")
    time.sleep(20)
    con = sqlite3.connect(db_path)
    failed = 0
    for form, ref in refs.items():
        row = con.execute("SELECT status, email_ok, confirm_ok, crm_ok, last_error FROM leads WHERE ref=?", (ref,)).fetchone()
        status, email_ok, confirm_ok, crm_ok, err = row
        good = status == "delivered" or (email_ok and status != "pending")
        failed += not good
        print(f"  {'pass' if good else 'FAIL'}  {form:9} {ref}  business email: {'yes' if email_ok else 'NO'}, "
              f"confirmation: {'yes' if confirm_ok else 'no'}, CRM: {'yes' if crm_ok else 'no'}  {err or ''}")
    failed += len(tests) - len(refs)
    print()
    if failed:
        print("Not all forms delivered. Check SMTP settings in the env file and: journalctl -u aviteus-leads -n 50")
        sys.exit(1)
    print("All three forms delivered. Now check each inbox (and junk folders) for the three test messages.")
    print("When they are there, record it in src/claims.json: lead-routing approved, with today's date and the inboxes.")


if __name__ == "__main__":
    main()
