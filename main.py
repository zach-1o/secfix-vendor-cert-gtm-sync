"""Vendor-Cert-to-GTM Sync (Secfix pitch demo).
Reads vendor certification findings, dedupes them into a central GTM data
layer, flags expiring certificates / changed digests, drafts a one-paragraph
AE outreach brief WITH its source link, and nudges owners of audit findings
stuck without a linked corrective action. Stdlib only.
"""
import json, datetime

TODAY = datetime.date(2026, 12, 7)
EXPIRY_WINDOW_DAYS = 60

def load(name):
    with open(f"data/{name}") as f:
        return json.load(f)

def dedupe(vendors):
    seen, out = set(), []
    for v in vendors:
        key = (v["vendor"], v["cert"], v["expiry"])
        if key not in seen:
            seen.add(key); out.append(v)
    return out

def status(v):
    exp = datetime.date.fromisoformat(v["expiry"])
    days = (exp - TODAY).days
    return "EXPIRED" if days < 0 else ("EXPIRING_SOON" if days <= EXPIRY_WINDOW_DAYS else "OK"), days

def ae_brief(v):
    st, days = status(v)
    return (f"{v['vendor']} — {v['cert']} {st.lower().replace('_',' ')} "
            f"({days} days to expiry, {v['expiry']}). "
            f"Source: {v['source']} (digest updated {v['digest_updated']}).")

def main():
    vendors = dedupe(load("vendors.json"))
    issues = load("issues.json")
    print(f"GTM data layer: {len(vendors)} deduped vendor records")
    for v in vendors:
        st, days = status(v)
        print(f"  [{st}] {v['vendor']} {v['cert']} expires {v['expiry']} ({days}d)")
        if st != "OK":
            print("  AE brief:", ae_brief(v))
    print("Issues tracker — findings without a corrective action:")
    stuck = [i for i in issues if not i.get("corrective_action")]
    for i in stuck:
        print(f"  NUDGE {i['id']}: {i['finding']} ({i['control']}) — no corrective action linked")
    if not stuck:
        print("  none — all findings have a corrective action")

if __name__ == "__main__":
    main()
