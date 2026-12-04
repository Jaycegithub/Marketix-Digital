"""Builds launch-qa-report.html (screenshots embedded) + PDF."""
import base64, io, html
from PIL import Image

def img(f, w=None):
    im = Image.open(f).convert('RGB')
    if w and im.width > w: im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, 'JPEG', quality=78)
    return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()

D, C, T, R = 'DONE', 'TO CONFIRM', 'TO DO', 'DONE – recommendation'
def badge(s):
    cls = 'todo' if s.startswith('TO DO') else 'conf' if ('TO CONFIRM' in s or 'confirm' in s) else 'ok'
    return f'<span class="b {cls}">{html.escape(s)}</span>'

perf = [
 ('Core Web Vitals (LCP, INP, CLS)', 'DONE (lab) – field data TO CONFIRM',
  'Lighthouse lab test on 7 key pages (home, Investment Briefing, Search Intelligence, Digital PR, SEO Agency Sydney, an industry page, an article):<br>'
  '• <b>CLS</b> 0 on mobile, 0–0.06 on desktop – good (limit 0.1).<br>'
  '• <b>INP</b> (lab proxy: Total Blocking Time) 0–120 ms – good (limit 200 ms).<br>'
  '• <b>LCP</b> desktop 1.2–2.5 s – good. Mobile 3.6–5.3 s (article 8.8 s) in our lab test. Our test machine reaches the site through a proxy without HTTP/2, which inflates mobile times, so please confirm with Google’s own data: PageSpeed Insights and Search Console → Core Web Vitals (INP is only measured from real visitors).',
  'Fig. 9–11'),
 ('Image optimisation, lazy loading and caching', R,
  'All site images are WebP. The 3 November articles that still used large PNG featured images (1.6–2 MB each) were converted today (now 59–107 KB), plus 5 PNG/JPG images inside the “Organic Enquiries” article. '
  'Lazy loading on (Elementor optimised image loading + lazy background images). No broken images on any page at desktop, tablet or mobile. '
  'Caching: WP-Optimize page cache + gzip, Cloudflare CDN. <b>Recommendation:</b> browser cache for images/JS is 2 days (CSS 30 days) – in Cloudflare → Caching → Configuration set <i>Browser Cache TTL</i> to “Respect Existing Headers” so the 1-year headers from WP-Optimize apply.', ''),
 ('Oversized scripts, unused assets, render-blocking resources', D,
  'No oversized files. JS is minified; marketing tags (GA4, GTM, Ads, Bing, Meta, HubSpot) load on first interaction so they don’t block the page. '
  'Remaining render-blocking files are jQuery and Elementor’s page CSS (standard for Elementor; CSS merging is deliberately off because it broke page styling). Unused JS ≈130 KB, mostly Elementor Pro and the slider library. '
  'Fixed today: Google’s “Follow on Google” script loaded twice on all 81 articles (caused a JavaScript error) – now loads once.', ''),
 ('Mobile page load performance', 'Acceptable – confirm with PageSpeed Insights',
  'Mobile Lighthouse performance 67–82 on key pages (articles 65), Accessibility 100, Best Practices 96–100, SEO 100. Cached HTML is returned in 0.33–0.52 s. No layout shift on mobile.', 'Fig. 9, 11'),
 ('Server error logs, PHP warnings, fatal errors', 'DONE (site level) – server log TO CONFIRM',
  'WordPress debug mode is off. No PHP warnings, notices, fatal errors or debug output visible on any of the 188 pages (checked at 3 screen sizes). WPCode error log empty, no snippet errors. Rank Math 404 log empty. '
  'Server-level PHP error log can only be read in cPanel → Metrics → Errors (and File Manager → error_log) – please check it.', ''),
 ('Website can handle normal production traffic', D,
  'Cloudflare CDN in front, WP-Optimize page cache with preload, PHP memory 768 MB. Cached pages respond in 0.33–0.52 s (uncached 1.8 s). '
  'Note: InMotion shared hosting has process limits – they were reached twice when the whole cache was purged during heavy crawling (Nov 27, Dec 4). Cache purging is now targeted to avoid this. Monitor cPanel → Resource Usage; upgrade the plan if traffic grows significantly.', ''),
]

launch = [
 ('Deploy WordPress to the correct production environment', D,
  'WordPress is live on https://marketixdigital.com.au (InMotion, behind Cloudflare). WordPress Address and Site Address = https://marketixdigital.com.au; environment type = production.', 'Fig. 1–3'),
 ('Production website loads correctly over HTTPS', D,
  'All http:// and www addresses 301 to https://marketixdigital.com.au (inner pages keep their path). HSTS on (1 year). No mixed content found. SSL grade: please add the SSL Labs result (ssllabs.com/ssltest).', 'Fig. 5'),
 ('Remove staging-only indexation restrictions', D,
  '“Discourage search engines” = No. robots.txt allows crawling. All 185 public pages have <i>index, follow</i>. Only the 3 thank-you pages are noindex, by design. The staging site (dev.) redirects to live.', 'Fig. 6–7'),
 ('Test navigation, forms, CTAs and tracking on the live domain', 'DONE – email delivery TO CONFIRM',
  'Header (36 links) and footer (23 links) all load; mobile menu opens and works. 149 form instances across the site – all have a submit button, spam protection (Turnstile, honeypot, hidden page field) and redirect to /thank-you/; real enquiries were received on 1–2 Dec. '
  'Every page links to the Investment Briefing (1,727 links) and Search Intelligence page (947 links) – all load. GA4, GTM, Google Ads, Bing and Meta tags fire on the live site. '
  '<b>To confirm by a person:</b> one test submission per form type reaches the inbox and the sender gets the confirmation email (automated tests are blocked by Turnstile).', 'Fig. 4, 12–13'),
 ('Crawl production for 404s, 5xx, incorrect redirects and broken links', D,
  '188 pages, 767 unique internal links and images: <b>0</b> 404s, <b>0</b> 5xx errors, <b>0</b> redirecting internal links. No references to the dev or old-site domains on any page. Unknown URLs return a proper 404 page.', 'Fig. 14'),
 ('Verify canonical URLs, robots.txt and XML sitemap', D,
  'All 185 indexable pages have a self-referencing canonical. robots.txt is correct and lists the sitemap. Sitemap index has 3 sitemaps with 185 URLs (97 pages, 81 articles, 7 categories) – thank-you pages excluded.', 'Fig. 6–7'),
 ('Google Search Console verification remains functional', 'DONE – TO CONFIRM in GSC',
  'The same verification meta tag is on all 188 pages. Please confirm Search Console → Settings → Ownership verification shows “Verified”.', ''),
 ('Submit the production sitemap to Search Console', T,
  'Search Console → Sitemaps → add <code>sitemap_index.xml</code> → Submit (screenshot the “Success” status). Rank Math is not connected to Search Console, so this must be done in GSC.', ''),
 ('Verify GA4 and Google Ads tracking on the live website', 'DONE – DebugView test TO CONFIRM',
  'GA4 G-FDJ8VGTY39 (1 page view per page, no duplicates), GTM-WNVB8TQ, Google Ads AW-752796341 (conversion linker cookie set), Bing UET and Meta Pixel all fire. phone_click / email_click / form_submission events are sent to GA4. Please run one GTM Preview + GA4 DebugView test with a real form submission and confirm Google Ads → Goals → Conversions shows “Recording conversions”.', ''),
 ('Check server logs and investigate major errors', 'DONE (site level) – server log TO CONFIRM', 'See “Server error logs” above. No site errors found.', ''),
 ('Repeat key technical SEO and tracking checks during the first 24–72 hours', 'Scripts ready',
  'All checks used today are saved and can be re-run (full crawl, 3-screen layout check, canonical/robots/sitemap, tracking requests). Recommended: re-run at +24 h and +72 h after any major change.', ''),
 ('Monitor Search Console coverage, crawling and organic landing pages', T,
  'Weekly for the first month: GSC → Pages (indexed vs not indexed, 404s), Settings → Crawl stats (errors / response time), Performance → Pages (compare top landing pages with the previous period) and GA4 → Landing page report.', ''),
]

fixed = [
 'Google “Follow on Google” script loaded twice on all 81 Insights articles (JavaScript error) – duplicate removed from the article template.',
 'Menu parents “Our Services”, “Insights” and “Tools” had no link target (Accessibility 95 / SEO 92 on every page) – fixed; Lighthouse now Accessibility 100 / SEO 100.',
 '3 article featured images were 1.6–2 MB PNGs – converted to WebP (59–107 KB); 5 images inside the “Organic Enquiries” article converted too.',
 'Elementor CSS cache rebuilt; all 127 page stylesheets confirmed loading.',
]
notes = [
 '“International SEO Agency” button on the homepage and 8 city pages has no link because the International SEO page has not been built yet – link it once the page exists.',
 'GoodReviews widget (loaded via GTM) shows a harmless JavaScript error on some tablet/mobile pages – third-party script; can be limited in GTM to the pages that show reviews.',
 '“$xx,xxx” text on “How to build a business case for SEO” is intentional example text in the article, not a placeholder.',
 'Google Ads remarketing page view is sent twice per page (audience lists only, not conversions) – optional GTM clean-up.',
]

figs = [
 ('s-home-desktop.png', 'Fig. 1 – Live homepage, desktop (1440px)', 900),
 ('s-home-tablet.png', 'Fig. 2 – Live homepage, tablet (768px)', 420),
 ('s-home-mobile.png', 'Fig. 3 – Live homepage, mobile (390px)', 300),
 ('s-mobile-menu.png', 'Fig. 4 – Mobile menu opens', 300),
 ('s-https-redirect.png', 'Fig. 5 – http://marketixdigital.com.au/about/ lands on the HTTPS page', 900),
 ('s-robots.png', 'Fig. 6 – robots.txt', 700),
 ('s-sitemap.png', 'Fig. 7 – XML sitemap index', 800),
 ('s-dev-redirect.png', 'Fig. 8 – dev.marketixdigital.com.au redirects to the live site', 900),
 ('s-lh-home-mobile.png', 'Fig. 9 – Lighthouse, homepage, mobile', 800),
 ('s-lh-home-desktop.png', 'Fig. 10 – Lighthouse, homepage, desktop', 800),
 ('s-lh-sydney-mobile.png', 'Fig. 11 – Lighthouse, SEO Agency Sydney, mobile', 800),
 ('s-investment-briefing.png', 'Fig. 12 – Investment Briefing page (CTA target)', 900),
 ('s-search-intelligence.png', 'Fig. 13 – Search Intelligence & Advisory page (CTA target)', 900),
 ('s-404.png', 'Fig. 14 – 404 page for unknown URLs', 900),
]

def table(rows):
    out = ['<table><thead><tr><th>#</th><th>Item</th><th>Status</th><th>Findings / evidence</th><th>Screenshot</th></tr></thead><tbody>']
    for i, (item, st, det, fig) in enumerate(rows, 1):
        out.append(f'<tr><td>{i}</td><td><b>{html.escape(item)}</b></td><td>{badge(st)}</td><td>{det}</td><td>{fig}</td></tr>')
    return ''.join(out) + '</tbody></table>'

lh = [('Homepage', '67 / 86', '100', '100', '5.3 s / 1.7 s', '0 / 0'),
      ('Investment Briefing', '82 / 92', '100', '100', '3.6 s / 1.2 s', '0 / 0.05'),
      ('Search Intelligence', '79 / 92', '100', '100', '4.0 s / 1.4 s', '0 / 0.03'),
      ('Digital PR', '79 / 92', '100', '100', '3.9 s / 1.3 s', '0 / 0.03'),
      ('SEO Agency Sydney', '81 / 93', '100', '100', '3.8 s / 1.2 s', '0 / 0.02'),
      ('Industry (SaaS)', '76 / 91', '100', '100', '3.9 s / 1.4 s', '0 / 0.04'),
      ('Article (301 redirects)', '65 / 81', '100', '100', '8.8 s / 2.5 s', '0 / 0.06')]
lht = '<table class="lh"><thead><tr><th>Page</th><th>Performance (mobile / desktop)</th><th>Accessibility</th><th>SEO</th><th>LCP (mobile / desktop)</th><th>CLS (mobile / desktop)</th></tr></thead><tbody>' + \
      ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in lh) + '</tbody></table>'

doc = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Launch QA Report</title><style>
:root{{--ink:#121F3D;--mut:#5b6785;--line:#dfe4f0;--blue:#3D68EA;--bg:#fff}}
body{{font:14px/1.5 -apple-system,Segoe UI,Roboto,Arial,sans-serif;color:var(--ink);background:var(--bg);margin:0;padding:32px 16px}}
main{{max-width:1180px;margin:0 auto}} h1{{font-size:26px;margin:0 0 4px}} h2{{font-size:19px;margin:36px 0 10px;border-bottom:2px solid var(--blue);padding-bottom:4px}}
.sub{{color:var(--mut);margin:0 0 20px}} table{{width:100%;border-collapse:collapse;margin:8px 0 16px;font-size:13px}}
th,td{{border:1px solid var(--line);padding:8px;vertical-align:top;text-align:left}} th{{background:#F4F6FC}}
td:first-child{{width:22px}} td:nth-child(2){{width:190px}} td:nth-child(3){{width:150px}} td:nth-child(5){{width:70px}}
.lh td,.lh th{{width:auto!important;text-align:center}} .lh td:first-child{{text-align:left}}
.b{{display:inline-block;padding:2px 8px;border-radius:10px;font-size:12px;font-weight:600}} .ok{{background:#e3f6e8;color:#14632d}} .conf{{background:#fff3d6;color:#7a4b00}} .todo{{background:#fde4e4;color:#8a1c1c}}
ul{{margin:6px 0 16px 18px;padding:0}} li{{margin:3px 0}} figure{{margin:18px 0;page-break-inside:avoid}} figure img{{max-width:100%;border:1px solid var(--line);border-radius:6px}}
figcaption{{color:var(--mut);font-size:12px;margin-top:4px}} .grid{{display:flex;flex-wrap:wrap;gap:16px}} code{{background:#F4F6FC;padding:1px 4px;border-radius:3px}}
@media(max-width:700px){{table,thead,tbody,tr,th,td{{display:block;width:auto!important}} thead{{display:none}} tr{{border-bottom:2px solid var(--line);margin-bottom:8px}} td{{border:0}}}}
@media print{{body{{padding:0}} h2{{page-break-after:avoid}} tr{{page-break-inside:avoid}}}}
</style></head><body><main>
<h1>Marketix Digital – Launch &amp; Performance QA Report</h1>
<p class="sub">https://marketixdigital.com.au · checked 4 December 2026 · 188 pages tested at desktop (1440px), tablet (768px) and mobile (390px)</p>
<p><span class="b ok">DONE</span> verified on the live site &nbsp; <span class="b conf">TO CONFIRM</span> needs a person or an account we can’t access &nbsp; <span class="b todo">TO DO</span> action required</p>
<h2>1. Performance, server and stability</h2>{table(perf)}
<h3>Lighthouse lab results (after today’s fixes)</h3>{lht}
<p class="sub">Lab test from our test machine (no HTTP/2 through its proxy, so mobile times are on the slow side). Use PageSpeed Insights / Search Console Core Web Vitals for Google’s official field data.</p>
<h2>2. Launch and post-launch checks</h2>{table(launch)}
<h2>3. Issues fixed today</h2><ul>{''.join(f'<li>{html.escape(x)}</li>' for x in fixed)}</ul>
<h2>4. Notes (no action needed now)</h2><ul>{''.join(f'<li>{html.escape(x)}</li>' for x in notes)}</ul>
<h2>5. Screenshots</h2>
{''.join(f'<figure><img src="{img(f, w)}" alt="{html.escape(c)}" style="max-width:{w}px"><figcaption>{html.escape(c)}</figcaption></figure>' for f, c, w in figs)}
</main></body></html>'''
open('launch-qa-report.html', 'w').write(doc)
print('ok', len(doc) // 1024, 'KB')
