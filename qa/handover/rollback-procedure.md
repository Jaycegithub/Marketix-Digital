# Rollback procedure – marketixdigital.com.au

Use only if the WordPress site has a critical failure that cannot be fixed quickly.

## Before rolling back
1. Take a fresh backup of the current WordPress site: cPanel → Backup → download a **Home Directory** backup and a **MySQL database** backup (or phpMyAdmin → Export). This keeps any new leads, posts and changes.
2. Copy the current `.htaccess` (Rank Math → General Settings → Edit .htaccess, or cPanel File Manager).

## Option A – fix within WordPress (preferred, minutes)
- Restore the last working cPanel backup of the WordPress files + database (cPanel → Backup → Restore), or roll back the last change (Elementor → Revisions on the affected page/template).
- If pages look unstyled after a restore: Elementor → Tools → Regenerate CSS & Data, then WP-Optimize → Purge cache, then Cloudflare → Caching → Purge Everything.

## Restoring the WordPress site from a backup (files, database and rules)
Backups available: **InMotion Backup Manager** (automatic cloud backups of the home directory and all MySQL databases every 3 days)
and **UpdraftPlus** (Settings → UpdraftPlus Backups; database, plugins, themes, uploads and other files).

1. **Keep newer leads first.** Elementor → Submissions → export all entries to CSV (enquiries received after the backup date
   would otherwise be lost). The lead emails in info@marketix.info remain as a second record.
2. **Save the current `.htaccess`** (Rank Math → General Settings → Edit .htaccess) – it holds the redirect rules.
3. **Restore**
   - UpdraftPlus: Settings → UpdraftPlus Backups → Existing backups → **Restore** on the chosen date → tick Database, Plugins,
     Themes, Uploads, Others → Restore. Log in again when asked.
   - or InMotion: cPanel → Backup Manager → choose the date → restore **Files** (folder `/wordpress-marketix`) and **Databases**
     (the WordPress database), one after the other.
4. **Rules:** if redirects stop working, paste the saved `.htaccess` back (the copy in the project files is `htaccess-production.txt`).
5. **Rebuild caches:** Elementor → Tools → Regenerate CSS & Data → WP-Optimize → Purge cache → Cloudflare → Caching →
   Configuration → Purge Everything.
6. **Validate:** homepage and 3–4 key pages load and are styled; submit one test enquiry (Turnstile needs a real browser) and
   confirm the email arrives; check Elementor → Submissions; re-import or re-enter any leads exported in step 1 if needed.

## Option B – put the old website back on the main domain
1. **Full original site (preferred):** restore the original MotoCMS backup (files + database) into its folder on the InMotion server.
   **Emergency fallback:** the static copy of the old site at old.marketixdigital.com.au can be served instead (pages only – its forms will not send enquiries).
2. In cPanel → **Domains**, change the document root of `marketixdigital.com.au` from the WordPress folder to the old-site folder.
3. Restore the original `.htaccess` for the old site.
4. Cloudflare → Caching → **Purge Everything**. DNS does **not** need to change (same server, same Cloudflare records).
5. Check https://marketixdigital.com.au loads the old site, and test the contact form/phone links.

## Returning to WordPress afterwards
Point the document root back to the WordPress folder, restore the WordPress `.htaccess`, purge WP-Optimize and Cloudflare caches.

## Who to contact
- Hosting (server, backups, document root): InMotion Hosting support
- DNS/CDN: Cloudflare account owner
