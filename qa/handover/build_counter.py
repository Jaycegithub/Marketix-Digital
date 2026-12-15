"""Builds audit-response-dec15.html + PDF: response to the 15 Dec 2026 'Final website audit'."""
import html

FIXED, CONF, ACT, NOTE = 'Fixed', 'Awaiting test', 'Action needed', 'Clarified'
def badge(s):
    c = {'Fixed': 'ok', 'Awaiting test': 'conf', 'Action needed': 'todo', 'Clarified': 'info'}[s]
    return f'<span class="b {c}">{s}</span>'

rows_a = [
 ('A1', 'Repeated form field IDs: lower-form labels operate the upper form (Digital PR, Briefing, SEO Agency, Advisory; 31 of 42 pages)',
  'Confirmed. Elementor gives every form field the ID <code>form-field-&lt;name&gt;</code>, so pages with two forms repeat IDs.',
  'Fixed on 15 Dec: every form field ID is now unique per form (<code>form-field-&lt;name&gt;-&lt;form ID&gt;</code>), with label <code>for</code> and <code>aria-describedby</code> updated. Field names, lead emails, saved entries and tracking are unchanged; a helper script keeps Elementor’s server-side error messages next to the right field. Our retest: 0 repeated IDs and lower-form label clicks (name, objectives checkbox, budget radio) change only the lower form – Digital PR (390 and 1440 px), Investment Briefing, Search Intelligence &amp; Advisory, SEO Agency (768 px), SEO Agency Sydney (390 px) and Adwords – all 7 pages pass.',
  FIXED, 'Henzon’s acceptance test at 390/768/1440 px (label, tap and keyboard).'),
 ('A2', 'Prove a lead reaches Marketix for each form route',
  'Agreed this needs a person: Cloudflare Turnstile blocks automated submissions by design. Real enquiries have been saved since launch (e.g. 1–2 Dec, Contact Us and Investment Briefing). All 7 form templates send to info@marketix.info and shoaib@marketixdigital.com.au, send the sender a confirmation, save the entry and redirect to /thank-you/.',
  'Test plan below (one submission per form type, matched to entry, inbox and GA4/Tag Assistant).',
  CONF, 'Jayce + Henzon run one test per form on marketixdigital.com.au with “TEST” in the name, then delete the test entries.'),
 ('A2', 'GA4 records both form_submission and contact_us as key events',
  'Correct observation; it is a reporting setting, not a site defect. Each enquiry fires one form_submission (our site code) and GA4/GTM also counts contact_us.',
  'Recommendation: keep one key event per enquiry (contact_us is the primary Ads conversion, so un-mark form_submission as a key event or keep it as a normal event).',
  ACT, 'Henzon / Shoaib in GA4 → Admin → Key events.'),
 ('A3', 'Site administration email is a developer Gmail address',
  'Correct. WordPress “Administration Email Address” (site notices only, not enquiries) is a developer address.',
  'Ready to change on request; WordPress sends a confirmation link to the new address before it takes effect.',
  ACT, 'Shoaib to name the Marketix mailbox to use; Jayce changes it and the owner confirms the email.'),
 ('A4', 'Show the latest recoverable backup and restore steps',
  'InMotion Backup Manager keeps automatic backups of all files and databases every 3 days (cloud). UpdraftPlus is installed with a manual backup (4 Dec).',
  'Restore steps for files, database and .htaccess, cache rebuild, validation and protecting newer leads are now documented in the rollback procedure.',
  ACT, 'Schedule UpdraftPlus (files weekly, database daily) with remote storage (Google Drive) – needs the client’s Google login.'),
 ('A5', 'Six legacy URLs return 404 (/seo-agency-facebook-campaign/, four /seo-masterclass… paths, /white-label-seo/)',
  'Confirmed 404. These paths were not in the old-site crawl the migration was built from; the audit’s own data shows no Search Console activity, no ad final URLs and no backlinks. A 404/410 is the correct result for retired pages with no equivalent.',
  'Recommendation: keep them retired. Optional: return 410 (Gone) so search engines drop them faster (one .htaccess line supplied).',
  NOTE, 'Shoaib to confirm retirement.'),
 ('A5', 'Old tradie SEO guide (11 backlinks) ends on the Insights index',
  'Correct – there is no tradie SEO article on the new site.',
  'Recommendation: redirect it to /local-seo/ (closest live topic for trade businesses) instead of the Insights index.',
  ACT, 'Jayce changes one .htaccess line after Shoaib approves.'),
 ('A5', 'Handover count 335 vs 336',
  'The 336th URL is /cdn-cgi/l/email-protection – Cloudflare’s email-obfuscation link, not a page – so it was left out of the 48 “removed” URLs. 185 + 89 + 13 + 48 + 1 = 336.',
  'Since 4 Dec all 48 removed old URLs redirect: 32 industry pages → /industries/ (temporary until built), 12 articles → /insights/, 4 landing pages → homepage. 0 old URLs return 404.',
  NOTE, '–'),
]

rows_b = [
 ('B1', 'Report / free-audit buttons lead to a generic strategy-call form (12 pages)',
  'Correct; the forms do not record which report or audit was requested.',
  'Proposed: pass the request in the link (e.g. ?request=forklift-report) into a hidden form field so it appears in the lead email and entry, and adjust the page heading where needed.',
  ACT, 'Commercial decision for Shoaib and Henzon; Jayce implements once agreed.'),
 ('B1', '“International SEO Agency” links to a guide / has no link',
  'The International SEO Agency page is now live.',
  'All 10 “International SEO Agency” buttons (homepage, thank-you page, Sydney and 7 city pages) now link to /international-seo-agency/.',
  FIXED, 'Rank Math redirect for /international-seo/ still sends visitors to the homepage – point it to /international-seo-agency/ (301).'),
 ('B1', 'Article bylines lead to About',
  'Confirmed in the article template.',
  'The author photo, name and author box now link to /about/shoaib-mughal/ on all 83 articles.', FIXED, '–'),
 ('B1', '“Charities & NPF” label',
  'Confirmed on the Industries page.', 'Now reads “Charities & Non-Profits”, matching the page it links to.', FIXED, '–'),
 ('B1', '“here” link in the homepage Terms FAQ',
  'Confirmed.', 'Link text is now “Terms of Service PDF”.', FIXED, '–'),
 ('B1', 'Truncated “SEO Statistics 2022” anchor',
  'Not found in any page, template or article on the live site.', 'Please send the page URL and it will be fixed.', NOTE, 'Henzon to share the URL.'),
 ('B2', 'Paginated listings point their canonical to page one',
  'Confirmed for category archives (set deliberately earlier) and for /insights/page/N/.',
  'Category pages 2+ and /insights/page/N/ now use self-referencing canonicals (verified on /insights/page/2/).',
  FIXED, '–'),
 ('B2', 'Which category archives should be indexed (incl. Uncategorized)',
  'Seven categories are indexable and in the sitemap; Uncategorized holds 4 articles.',
  'Recommendation: move the 4 Uncategorized articles into real categories, then noindex Uncategorized.',
  ACT, 'Henzon decides; Jayce applies.'),
 ('B3', 'Doubled brand in titles (homepage, briefing, Digital PR)',
  'Confirmed on 18 pages, not 3.',
  'All 18 titles now end with a single “| Marketix Digital”.', FIXED, '–'),
 ('B3', 'Founder page has no meta description',
  'Confirmed.', 'Added: “Shoaib Mughal is the founder of Marketix Digital, an SEO strategist with 20+ years across engineering, enterprise technology and digital marketing.” His photo is now the page’s social image.', FIXED, '–'),
 ('B3', 'Incomplete Open Graph sets (13 flagged)',
  'Found 15 pages without a social image (incl. 7 category archives, Insights, Link Building, Google Ads calculator, Request a call back).',
  'All now have a Marketix social image.', FIXED, 'Thank-you pages are noindex and left as they are.'),
 ('B3', 'Homepage Open Graph locale en_US', 'Confirmed.', 'All pages now use og:locale en_AU (verified).', FIXED, '–'),
 ('B3', 'Homepage structured data: two names for one WebPage; HubSpot logo as main image',
  'Confirmed. Both came from the doubled title and the first image in the content.',
  'Both WebPage entries now share one name, and the hero image is the page’s primary image (also its social image).', FIXED, '–'),
 ('B4', 'Old dev URLs: an article loads at the root with an /insights/ canonical',
  'Confirmed: /&lt;article-slug&gt;/ returned the article (200) instead of redirecting.',
  'Any article requested outside /insights/ now 301-redirects to its correct URL (verified on /3-simple-ways-to-get-your-urls-indexed-by-google/), so Google consolidates the old dev URLs.',
  FIXED, 'Purge WP-Optimize’s page cache once so older cached copies of root URLs are dropped.'),
 ('B4', 'Cloudflare email-protection 404 flagged by Ahrefs', 'Agreed with the audit: not a real broken link (the browser renders a mailto link).', 'No change needed. Exclude /cdn-cgi/ in crawlers.', NOTE, '–'),
 ('B5', 'Performance', 'Agreed: mobile 96–98 and desktop 94–97 on the tested pages (after the Cloudflare HTML cache added on 4 Dec).',
  'Remaining suggestions (image dimensions, a few large images, unused JavaScript from Elementor) are minor and do not affect the pass.', NOTE, 'Optional clean-up.'),
]

def table(rows):
    h = ['<table><thead><tr><th>Ref</th><th>Audit finding</th><th>Our check</th><th>What we did / propose</th><th>Status</th><th>Next / owner</th></tr></thead><tbody>']
    for r in rows:
        h.append('<tr>' + ''.join(f'<td>{c}</td>' for c in r[:4]) + f'<td>{badge(r[4])}</td><td>{r[5]}</td></tr>')
    return ''.join(h) + '</tbody></table>'

tests = [
 ('SEO Form – General (Book a Strategy Call)', '/request-an-investment-briefing/'),
 ('Contact Us form', 'any page, bottom section (e.g. /about/)'),
 ('Search Intelligence form', '/search-intelligence-and-advisory/'),
 ('Google Ads form', '/adwords/ or /ppc-agency-sydney/'),
 ('Digital PR – hero and enquiry forms', '/digital-pr/ (both forms)'),
]
ttab = '<table class="t"><thead><tr><th>Form</th><th>Test page</th><th>Entry saved</th><th>Lead email (info@ + shoaib@)</th><th>Confirmation to sender</th><th>/thank-you/ + GA4 event</th></tr></thead><tbody>' + \
       ''.join(f'<tr><td>{a}</td><td>{b}</td><td>☐</td><td>☐</td><td>☐</td><td>☐</td></tr>' for a, b in tests) + '</tbody></table>'

doc = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Audit Response</title><style>
:root{{--ink:#121F3D;--mut:#5b6785;--line:#dfe4f0;--blue:#3D68EA}}
body{{font:13px/1.5 -apple-system,Segoe UI,Roboto,Arial,sans-serif;color:var(--ink);background:#fff;margin:0;padding:28px 16px}}
main{{max-width:1180px;margin:0 auto}} h1{{font-size:25px;margin:0 0 4px}} h2{{font-size:18px;margin:30px 0 8px;border-bottom:2px solid var(--blue);padding-bottom:4px}}
.sub{{color:var(--mut);margin:0 0 16px}} table{{width:100%;border-collapse:collapse;margin:8px 0 14px;font-size:12px}}
th,td{{border:1px solid var(--line);padding:7px;vertical-align:top;text-align:left}} th{{background:#F4F6FC}}
td:first-child{{width:30px;font-weight:600}} td:nth-child(2){{width:20%}} td:nth-child(5){{width:90px}}
.t td,.t th{{width:auto!important;font-weight:normal}} .t td:nth-child(n+3){{text-align:center;font-size:15px}}
.b{{display:inline-block;padding:2px 8px;border-radius:10px;font-size:11px;font-weight:600;white-space:nowrap}} .ok{{background:#e3f6e8;color:#14632d}} .conf{{background:#fff3d6;color:#7a4b00}} .todo{{background:#fde4e4;color:#8a1c1c}} .info{{background:#e8eefc;color:#22408f}}
.box{{background:#F4F6FC;border-left:4px solid var(--blue);padding:10px 14px;margin:12px 0}} code{{background:#F4F6FC;padding:1px 4px;border-radius:3px}}
ul{{margin:6px 0 12px 18px;padding:0}} li{{margin:3px 0}}
@media(max-width:700px){{table,thead,tbody,tr,th,td{{display:block;width:auto!important}} thead{{display:none}} tr{{border-bottom:2px solid var(--line);margin-bottom:8px}} td{{border:0}}}}
@media print{{body{{padding:0}} tr{{page-break-inside:avoid}} h2{{page-break-after:avoid}}}}
</style></head><body><main>
<h1>Response to the Final Website Audit (15 Dec 2026)</h1>
<p class="sub">marketixdigital.com.au · prepared by Jayce Cabangcala · 15 December 2026</p>
<div class="box"><b>Summary.</b> We checked every finding on the live site. The form defect (A1) is confirmed and fixed: form field IDs are now unique and lower-form labels only change the lower form; it is ready for Henzon’s acceptance test. Fourteen findings are fixed on the live site, several on more pages than the audit listed (e.g. 18 doubled titles, not 3). The remaining items are either a person-run test (A2), a decision for Marketix (admin email, backup storage, report forms, retired URLs, category indexing) or a clarification of the record.</div>
<p><span class="b ok">Fixed</span> live now &nbsp; <span class="b conf">Awaiting test</span> fix ready, needs the snippet saved or a person-run test &nbsp; <span class="b todo">Action needed</span> needs a Marketix decision or access &nbsp; <span class="b info">Clarified</span> no defect / record corrected</p>
<h2>A. Release-blocking items</h2>{table(rows_a)}
<h2>B. Customer journeys, SEO and performance</h2>{table(rows_b)}
<h2>A1 / A2 retest checklist</h2>
<p>Test at 390, 768 and 1440 px: click each label, tap each field and use the keyboard in both forms on Digital PR, Investment Briefing, SEO Agency and Search Intelligence &amp; Advisory, plus one city, one industry and the Google Ads page. Only the clicked form should respond. Then send one real enquiry per form type (name it “TEST”), tick each box below and delete the test entries afterwards.</p>
{ttab}
<h2>Changes made on the live site today</h2><ul>
<li>18 page titles: doubled “| Marketix Digital” removed.</li>
<li>Founder page: meta description and social image added.</li>
<li>15 pages and category archives: social sharing image added; homepage social and main schema image set to the hero image.</li>
<li>Category archives page 2+: self-referencing canonicals.</li>
<li>10 “International SEO Agency” buttons linked to the new service page.</li>
<li>Article bylines link to the founder page; “Charities &amp; Non-Profits” label; homepage Terms FAQ link text.</li>
<li>A1 form fix: unique field IDs on every form (WPCode “Audit Fixes (Dec 15)”) plus a helper script for server-side error messages.</li>
<li>/insights/page/N/ self-canonicals; article URLs outside /insights/ 301-redirect; og:locale en_AU.</li>
<li>Rollback procedure extended with backup restore steps.</li>
</ul>
</main></body></html>'''
open('audit-response-dec15.html', 'w').write(doc)
print('ok')
