# Post-launch migration audit (Dec 4, 2026) – partial

- `old-url-treatment.csv` – COMPLETE: all 336 URLs from the pre-launch MotoCMS crawl checked against the live site
  (185 unchanged 200, 89 moved 301, 13 awaiting migration 302, 49 removed 404).
- Not yet run (stopped to reduce server load while Screaming Frog was crawling): live WordPress page crawl
  (titles, meta, H1s, images, internal links) and the Insights article check. Script: `scratchpad/live/audit_post.py`
  (copy in `qa/scripts/audit_post.py`) – re-run when nobody is crawling or editing.
