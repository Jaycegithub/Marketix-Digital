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
  'Tested on 15 Dec by a person on marketixdigital.com.au: the enquiry email and the sender confirmation were both received.',
  FIXED, 'Delete the TEST entries in Elementor → Submissions.'),
 ('A2', 'GA4 records both form_submission and contact_us as key events',
  'Correct observation; it is a reporting setting, not a site defect. Each enquiry fires one form_submission (our site code) and GA4/GTM also counts contact_us.',
  'Done: form_submission is no longer a key event; contact_us (the primary Google Ads conversion) is the single key event per enquiry.',
  FIXED, '–'),
 ('A3', 'Site administration email is a developer Gmail address',
  'Correct. WordPress “Administration Email Address” (site notices only, not enquiries) is a developer address.',
  'Changed on 15 Dec to hello@marketix.info (Settings → General → Administration Email Address). Enquiry recipients are unchanged.',
  FIXED, '–'),
 ('A4', 'Show the latest recoverable backup and restore steps',
  'InMotion Backup Manager keeps automatic backups of all files and databases every 3 days (cloud). UpdraftPlus is installed with a manual backup (4 Dec).',
  'Restore steps for files, database and .htaccess, cache rebuild, validation and protecting newer leads are now documented in the rollback procedure.',
  ACT, 'Shoaib: connect UpdraftPlus to his Google Drive (Settings → UpdraftPlus Backups → Settings → Google Drive → authenticate) with files weekly / database daily, then Backup Now once. InMotion’s 3-day backups cover the site meanwhile.'),
 ('A5', 'Six legacy URLs return 404 (/seo-agency-facebook-campaign/, four /seo-masterclass… paths, /white-label-seo/)',
  'Confirmed 404. These paths were not in the old-site crawl the migration was built from; the audit’s own data shows no Search Console activity, no ad final URLs and no backlinks. A 404/410 is the correct result for retired pages with no equivalent.',
  'Done: retired and now return 410 (Gone), so search engines drop them.',
  FIXED, '–'),
 ('A5', 'Old tradie SEO guide (11 backlinks) ends on the Insights index',
  'Correct – there is no tradie SEO article on the new site.',
  'Done: /seo-guide-for-tradies/ now 301-redirects to /local-seo/ (closest live topic for trade businesses).',
  FIXED, '–'),
 ('A5', 'Handover count 335 vs 336',
  'The 336th URL is /cdn-cgi/l/email-protection – Cloudflare’s email-obfuscation link, not a page – so it was left out of the 48 “removed” URLs. 185 + 89 + 13 + 48 + 1 = 336.',
  'Since 4 Dec all 48 removed old URLs redirect: 32 industry pages → /industries/ (temporary until built), 12 articles → /insights/, 4 landing pages → homepage. 0 old URLs return 404.',
  NOTE, '–'),
]

rows_b = [
 ('B1', 'Report / free-audit buttons lead to a generic strategy-call form (12 pages)',
  'Correct; the forms do not record which report or audit was requested.',
  'Done (approved 15 Dec): the 12 report/audit buttons now carry the request (e.g. “SEO report (from the Uno Home Loans case study)”, “Australian Forklift Market Report”). The form shows “Your request: …” above the fields, and a hidden “Requested” field puts it in the lead email, the sender’s confirmation and the saved entry.',
  FIXED, '–'),
 ('B1', '“International SEO Agency” links to a guide / has no link',
  'The International SEO Agency page is now live.',
  'All 10 “International SEO Agency” buttons (homepage, thank-you page, Sydney and 7 city pages) now link to /international-seo-agency/.',
  FIXED, 'The old /international-seo/ URL now 301-redirects to /international-seo-agency/.'),
 ('B1', 'Article bylines lead to About',
  'Confirmed in the article template.',
  'The author photo, name and author box now link to /about/shoaib-mughal/ on all 83 articles.', FIXED, '–'),
 ('B1', '“Charities & NPF” label',
  'Confirmed on the Industries page.', 'Now reads “Charities & Non-Profits”, matching the page it links to.', FIXED, '–'),
 ('B1', '“here” link in the homepage Terms FAQ',
  'Confirmed.', 'Link text is now “Terms of Service PDF”.', FIXED, '–'),
 ('B1', 'Truncated “SEO Statistics 2022” anchor',
  'We searched the content of every page, template and article on the live site (Elementor data and article text) for a link containing “SEO Statistics” or “2022”. No truncated link exists today; the only “SEO Statistics” links have complete anchor text.',
  'No change needed. The flagged link was most likely on a page that has since been updated (the 42-page sample predates several fixes). If the audit register shows the exact page, send it and we will recheck it.', NOTE, '–'),
 ('B2', 'Paginated listings point their canonical to page one',
  'Confirmed for category archives (set deliberately earlier) and for /insights/page/N/.',
  'Category pages 2+ and /insights/page/N/ now use self-referencing canonicals (verified on /insights/page/2/).',
  FIXED, '–'),
 ('B2', 'Which category archives should be indexed (incl. Uncategorized)',
  'Seven categories are indexable and in the sitemap; Uncategorized holds 4 articles.',
  'Done: the 4 articles moved to Statistics (2), Press Release (1) and Research (1); Uncategorized is noindex and out of the sitemap. Six categories remain indexable.',
  FIXED, '–'),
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
<div class="box"><b>Summary.</b> We checked every finding on the live site. The form defect (A1) is fixed and only needs Henzon’s manual acceptance test (below). A2 passed a real test enquiry (lead email and confirmation received), the admin email is now hello@marketix.info (A3), and the legacy URLs are resolved (A5). One item waits on Shoaib: connecting UpdraftPlus to his Google Drive (A4); InMotion’s automatic backups cover the site meanwhile. All other findings are fixed or clarified, several on more pages than the audit listed (e.g. 18 doubled titles, not 3). The remaining items are either a person-run test (A2), a decision for Marketix (admin email, backup storage, report forms, retired URLs, category indexing) or a clarification of the record.</div>
<p><span class="b ok">Fixed</span> live now &nbsp; <span class="b conf">Awaiting test</span> fix ready, needs the snippet saved or a person-run test &nbsp; <span class="b todo">Action needed</span> needs a Marketix decision or access &nbsp; <span class="b info">Clarified</span> no defect / record corrected</p>
<h2>A. Release-blocking items</h2>{table(rows_a)}
<h2>B. Customer journeys, SEO and performance</h2>{table(rows_b)}
<h2>For Henzon: A1 acceptance test</h2>
<div class="box"><b>@Henzon – what we need and why.</b> The audit found that on pages with two forms, clicking a label in the <i>bottom</i> form (for example a budget option or “Name”) changed the <i>top</i> form instead, so a visitor could think they had filled in the form when they had not. We have fixed the cause (every form field now has its own unique ID) and our automated test passes on 7 pages. The audit asks for a <b>manual sign-off by you</b>, because real taps, keyboard use and screen sizes can behave differently from an automated browser. This is the last check before the A1 hold can be released.</div>
<p><b>How to test (about 15 minutes).</b> Use a normal browser (Chrome is fine) and resize it, or use DevTools device mode, to <b>390 px</b> (phone), <b>768 px</b> (tablet) and <b>1440 px</b> (desktop). On each page below, scroll to the <b>bottom</b> form and:</p>
<ul>
<li><b>Click the label text</b> next to a field (e.g. “Name”, an objectives checkbox, a budget option): only the bottom form should change and the cursor should stay in the bottom form.</li>
<li><b>Tap directly</b> into a few fields and type: text appears only in the bottom form.</li>
<li><b>Keyboard:</b> click the first bottom-form field and press Tab through the form: focus moves only through the bottom form’s fields.</li>
<li><b>Digital PR only:</b> leave all objectives unticked and press Submit on the bottom form: the error must appear in the bottom form. (Do not complete a submission.)</li>
</ul>
<p>Record the result in the table (✓ pass / ✗ fail with a screenshot). You don’t need to send any enquiry for this test.</p>
<table class="t"><thead><tr><th>Page</th><th>Bottom form</th><th>390 px</th><th>768 px</th><th>1440 px</th></tr></thead><tbody>
<tr><td>/digital-pr/</td><td>Digital PR enquiry (objectives + budget)</td><td>☐</td><td>☐</td><td>☐</td></tr>
<tr><td>/request-an-investment-briefing/</td><td>Contact Us</td><td>☐</td><td>☐</td><td>☐</td></tr>
<tr><td>/seo-agency/</td><td>Contact Us</td><td>☐</td><td>☐</td><td>☐</td></tr>
<tr><td>/search-intelligence-and-advisory/</td><td>Contact Us</td><td>☐</td><td>☐</td><td>☐</td></tr>
<tr><td>/seo-agency-melbourne/ (city)</td><td>Contact Us</td><td>☐</td><td>☐</td><td>☐</td></tr>
<tr><td>/industries/saas/ (industry)</td><td>Contact Us</td><td>☐</td><td>☐</td><td>☐</td></tr>
<tr><td>/adwords/ (Google Ads)</td><td>Contact Us</td><td>☐</td><td>☐</td><td>☐</td></tr>
</tbody></table>
<p>When all boxes are ticked, reply “A1 accepted” so Shoaib can release the hold. If anything fails, send the page, width and a screenshot to Jayce.</p>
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
<li>Report and audit requests: 12 buttons carry the requested item into the form, lead email, confirmation and saved entry.</li>
<li>Uncategorized articles recategorised; Uncategorized noindexed. Admin email set to hello@marketix.info.</li>
<li>Redirects: tradie SEO guide → /local-seo/, /international-seo/ → /international-seo-agency/ (301); six retired URLs return 410.</li>
<li>GA4: form_submission un-marked as a key event (contact_us remains).</li>
</ul>
</main></body></html>'''
open('audit-response-dec15.html', 'w').write(doc)
print('ok')
