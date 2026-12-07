"""Checks: dedupe works, expiry flagging is right, every AE brief carries a source link."""
import subprocess, sys
sys.path.insert(0, ".")
from main import dedupe, status, ae_brief, load

def check(name, cond):
    print(("PASS" if cond else "FAIL"), "-", name)
    return cond

ok = True
ok &= check("dedupe removes the duplicate Acme ISO 27001 record", len(dedupe(load("vendors.json"))) == 3)
ok &= check("BetaPay SOC 2 (20 Dec 2026) is EXPIRING_SOON", status(load("vendors.json")[2])[0] == "EXPIRING_SOON")
ok &= check("GammaSoft TISAX is OK", status(load("vendors.json")[3])[0] == "OK")
ok &= check("AE brief includes the source link", "https://" in ae_brief(load("vendors.json")[2]))
ok &= check("exactly 1 issue stuck without corrective action", len([i for i in load("issues.json") if not i.get("corrective_action")]) == 1)
print("ALL PASS" if ok else "SOME FAILED")
sys.exit(0 if ok else 1)
