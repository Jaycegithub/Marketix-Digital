# Marketix Digital – Website Handover Report

Site: https://marketixdigital.com.au (WordPress + Elementor Pro) – checked 4 Dec 2026

| # | Item | Status | Details / evidence |
|---|------|--------|--------------------|
| 1 | How the new WordPress website replaces the existing MotoCMS website | **DONE** | The WordPress site is live on the main domain https://marketixdigital.com.au (screenshots 1, 1b). The old MotoCMS site has been replaced; a static copy of it is kept at https://old.marketixdigital.com.au (screenshot 2, hidden from search engines via robots.txt). Old URLs are handled by permanent redirects in `.htaccess` and Rank Math (e.g. `/blog/…` → `/insights/…`). The staging site https://dev.marketixdigital.com.au now redirects to the live site (screenshot 3). |
| 2 | Production server, document root, PHP version, database, hosting requirements | **DONE** | Host: InMotion Hosting (Linux, Apache), behind Cloudflare. PHP **8.3.37**, database **MariaDB 10.11.20**, WordPress **7.1.5**, theme Astra 4.14.3 + Marketix child theme, Elementor/Elementor Pro 4.4.2. PHP memory limit 768M, max upload/post 512 MB, max input vars 6200, GD + ZIP installed, write permissions OK, debug off. Requirements met (WordPress recommends PHP 8.3+, MariaDB 10.6+, HTTPS). Document root: `/home/marke359/wordpress-marketix` (cPanel → Domains); SSL: AutoSSL (Let’s Encrypt), expires 10 Feb 2027, auto-renews. |
| 3 | Whether DNS changes are required | **DONE** – no further changes required | DNS is managed in **Cloudflare** (nameservers `brad.ns.cloudflare.com`, `gwen.ns.cloudflare.com`); the main domain and `www` are proxied through Cloudflare to the InMotion server, `www` redirects to the main domain. `old.` and `dev.` point directly to the InMotion server (209.182.200.30). The site is already live, so no DNS change is needed for handover. |
| 4 | Complete backup of the existing live website, database and `.htaccess` | **DONE** (off-server copy recommended) | Old MotoCMS site files: `public_html.zip` (6.48 GB, 11 Nov 2026) in the cPanel home directory; old database `marke359_motocms` still on the server; static copy of the old front end at old.marketixdigital.com.au; `.htaccess` copy in the project files (`htaccess-production.txt`). Recommended: download the zip + a database export to off-server storage (e.g. Google Drive). |
| 5 | Separate backup of the final staging WordPress website and database | **DONE** (schedule to set) | InMotion Backup Manager takes automatic cloud backups every 3 days of all files + databases (latest 3 Dec 2026). UpdraftPlus is installed with a manual backup of the final site (4 Dec 2026, database + plugins + themes + uploads). To do: set the UpdraftPlus schedule (files weekly, database daily) with remote storage (Google Drive). |
| 6 | Rollback procedure if deployment fails | **DONE** | Documented in `rollback-procedure.md` (attached). |
| 7 | Deployment ownership, access credentials and cutover window | **TO CONFIRM** | Cutover is **complete** – the WordPress site is live. To confirm in the handover: who owns the InMotion, Cloudflare and domain-registrar accounts; that all admin/hosting/Cloudflare/Google (GA4, GTM, Search Console) access is transferred to the client; the go-live date. Credentials should be handed over separately (password manager), not in this report. |

## Screenshots
1. `1-live-homepage.png` – live WordPress site, desktop
2. `1b-live-homepage-mobile.png` – live WordPress site, mobile
3. `2-old-site-copy.png` – static copy of the old site at old.marketixdigital.com.au
4. `3-dev-redirects-to-live.png` – dev.marketixdigital.com.au now lands on the live site
