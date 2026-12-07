# Vendor-Cert-to-GTM Sync — Secfix

Built for Amit Sahu's application — IIT Madras, Computer Science, Bengaluru, India. Available full-time now, remote from India.

## The problem
Secfix's new GTM Engineering team (first India hires) replaces scattered BDR/AE setups with one central GTM data layer. Secfix AI agents research vendors and find certifications (ISO 27001, SOC 2, TISAX), and the Issues tracker holds audit findings. The gap this closes: vendor certification changes and audit findings stuck without a corrective action never reach the GTM data layer, so AEs outreach with stale vendor data.

## What this does
See `main.py` — runnable with the Python standard library only, no API keys needed.
A deterministic mock stands in where a real LLM API would plug in (marked `LLM_SEAM` in the code); swap that function for an OpenAI/Gemini/Claude call and nothing else changes.

## Run it
```bash
python3 main.py        # demo on the sample data in data/
python3 eval.py        # runs the checks and prints a pass/fail report
```

## Push it to GitHub
```bash
cd secfix-vendor-cert-gtm-sync
git init
git add .
git commit -m "Initial commit: Vendor-Cert-to-GTM Sync — Secfix"
git branch -M main
git remote add origin https://github.com/zach-1o/secfix-vendor-cert-gtm-sync.git
git push -u origin main
```
Repo name: `secfix-vendor-cert-gtm-sync` — create it on github.com/zach-1o first (empty repo, no README).
