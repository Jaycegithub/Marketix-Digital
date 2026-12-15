# Marketix Digital – Elementor build conventions

The site is built on the dev WordPress install (dev.marketixdigital.com.au) with Elementor + Elementor Pro.
Follow these rules on every page you build or edit.

## Content
- **Content must match the live page (marketixdigital.com.au) exactly.** Don't add copy, section labels, buttons or paragraphs
  that the live page doesn't have, and don't drop any (including links like "Local SEO Agency" or "Get a proposal").
  Design changes are fine; wording changes are not. Before finishing a page, diff its visible text against the live page.

## Layout & spacing
- Top-level sections are boxed at **1400px**.
- **Padding standard (global, not optional)** – source: the client's "Padding Arrangement for creating page" Google Doc
  (1iYNxnni5XS89mHp5cFb9-SfxZRD90cNU2sg-f546Nh0). Identify the container hierarchy first, then apply:
  1. **Main section** (top-level container): always `100px 10px` (mobile keeps 40px top/bottom, 10px sides).
  2. **Flex/Grid parent whose child containers have NO background**: `5px 0 0 0`.
  3. **Flex/Grid parent whose child containers HAVE a background/image**: `10px` all sides. When a section's children are
     background cards, keep (or add) this 10px Flex/Grid wrapper inside the section – it's required, not redundant.
  4. **Section with ONLY ONE child container that has a background** (e.g. a CTA panel): add an **"Inner Content" container
     (`10px` padding)** inside the background container and put all the content in it; the inner container takes the panel's
     row/column layout. The background container keeps its background and its desktop design padding but gets no extra side
     padding on tablet/mobile (section 10 + inner 10 = 20px). Leaf containers inside the inner container get `0`.
  5. **Container with only direct content** (no nested containers): leave Elementor's default `10px` (remove custom padding).
  6. Containers with their own background/border/shadow (cards, panels) keep their own padding – don't override designs.
  - **No redundant wrappers:** don't put a single row/column wrapper whose children have no background inside a section –
    make the section itself the flexbox/grid. Only create extra containers when rules 3/4 require them.
    Script: `scratchpad/wp/v78/flatten.py`.
  - Edge cases: a plain leaf container sitting beside background cards inside a 10px parent gets `0`; a leaf container inside a
    "mixed" parent (content + containers, parent keeps default 10px) gets `0`; a widget placed directly in a section or in a
    `5px 0 0 0` parent gets `_padding: 0 10px 0 10px`. Template wrapper sections (e.g. Founder Video) stay at 0.
  - A column whose *parent* panel carries the background (e.g. the white form half of the Contact Us panel) is part of that
    panel's design: it keeps its design padding (56/48px, tablet 40px, mobile 30/20px), not the default 10px.
  - Remove tablet/mobile padding overrides on containers the rules set, so there's no double padding.
  - **Priority:** content must sit **20px** from the viewport edge on mobile and tablet, consistently across sections.
    Verify by measuring on a preview (390 / 768 / 1440px) before saving. Script: `scratchpad/wp/v78/padfix.py <page_id> dry|preview|save`.
- Use as few containers as possible. If something can be a single widget (Icon Box, Image, Heading), don't wrap it in a container.
- Adjacent sections must not share the same background. Alternate white (`White`), light blue (`Light Blue`) and dark navy (`Primary`);
  clients want dark blue sections used, not only white/light blue.

## Cards & grids
- **Buttons inside grid/row cards must line up.** When a grid (or row) of cards contains buttons or link-style actions
  ("View case study →", "Get Started"), give the widget directly above the action `_flex_size: grow` (Advanced → Layout → Size: Grow)
  so the actions sit at the same height in every card of a row. Keep the grid's items stretched (don't set align-items: center).
- Card style: white background, 1px `border black` border, 16px radius, soft shadow; 32px padding (20px mobile).
- **Cards on dark navy sections** use the homepage "Selected Work" style instead of white: background `blue front bg`
  (#121F3D), border `border white`, hover border `Secondary`, titles `White`, body `white text`.

## Widgets & icons
- **No HTML widgets.** Build everything with native Elementor widgets.
- Icons are SVG files in the Media Library (`marketix-glyph-<name>.svg`, white line glyphs). The gradient tile is CSS:
  Icon Box → View **Stacked**, Secondary colour white, CSS class `mx-gradient-icon` (rules live in Site Settings → Custom CSS).
  Icon List chips use the class `mx-gradient-chip`.
- Prefer icons + normal-weight text over old raster icon images. New illustrations should be on-brand SVGs (`marketix-illus-*.svg`).
- Never put invented statistics in illustrations or copy.

## Typography & colour (global styles)
- Section label (only where the live page has one): `Top title` + Secondary colour. H2: `Secondary` typography + Primary colour. Body: `Text` + Text colour.
- Card titles: `Heading 20` (bold, ID 380c6e8) in Primary.

## Reusable templates (Templates → Saved Templates)
- Forms: **Book A Strategy Call Form** (ID 1176, hero) and **Contact Us Form** (ID 1178, footer) – templates contain only the form;
  card text stays on the page. Which hero form/text each page uses is set in the client's tracker sheet (column D):
  - **SEO Form - General** = template 1176 with the current card text – don't edit it.
  - **Search Intelligence Form** (ID 2906) and **Google Ads Form** (ID 2908, Adwords + PPC Agency Sydney) = own form templates
    whose fields match their docs exactly (placeholder "goals and challenges", revenue options as written in the docs).
  - **Digital PR Form** (ID 2903, form name "Digital PR - Hero") and **Digital PR Enquiry Form** (ID 3627, "Digital PR - Enquiry",
    bottom of /digital-pr/) – same fields (Nov 25 brief): Full name, Job title, Work email, Phone number, Company name, Website URL,
    objectives (checkbox group, class `mx-required-group`), monthly investment (radio) + "AUD, excluding GST" note (form HTML field),
    commercial objectives textarea; button "Book a Digital PR Strategy Call". Lead/confirmation email tables list every field.
    Keep the two templates in sync (`qa/scripts/digital-pr-form/form_build.py`). The Digital PR page's bottom contact panel uses
    3627 instead of 1178 (exception to the contact-section rule); its "Book A Strategy Call" buttons link to `#digital-pr-strategy`
    and its Our Approach section is a page-local copy of 1270 (so that button can point to the form).
  - **Custom Code 3624 "Form Fixes"** (site-wide, body_end): blocks a send when a required checkbox group (`mx-required-group`)
    has nothing ticked (Elementor ignores "required" on checkbox groups) and strips spaces from phone fields (Elementor's tel
    validation rejects "0400 000 000").
  - Always copy field labels, placeholders and dropdown options verbatim from the form doc, and verify the rendered form.
- **Featured In The Media**, **Reviews Section**, **Our Approach Section**.
- **Founder Video Section** (ID 2070): white section with a navy panel – heading, copy, callout and the founder YouTube video.
  Embed with a Template widget in a zero-padding wrapper container (as on the homepage); keep it next to non-white sections.
  **Founder Video Section - Light** (ID 2235): same content, Light Blue section with a white bordered panel – use it under
  navy heroes so dark doesn't follow dark (Sydney, Enterprise SEO, eCommerce SEO).
- Case study cards (grid + "View All Case Studies" button; section heading stays on the page):
  **Case Studies - True Protein, Total Image Group, Snap Shades** (eCommerce, Enterprise) and
  **Case Studies - Uno Home Loans, True Protein, Circles Life** (Sydney).
- **Areas We Service** (ID 2333): the whole areas block – label, H2, intro, "SEO Agency <City>" buttons and the branded
  Australia map (`marketix-illus-australia-map.svg`) with one pin per city. Hovering a button highlights its pin (Custom Code
  "Areas Map Pins", ID 2319, uses the `mx-area-btns` / `mx-area-map` / `mx-pin` classes). Embed with a Template widget inside
  the page's own section (the section keeps its background/padding); keep pin titles equal to the city names.
- Client logo grids must match "Featured In The Media": 6 columns, white bordered cells ~102px tall.
- **Featured In The Media** (template **1184**) is the only copy of the media logo grid – the homepage uses it too (its old
  page-local copy was replaced Nov 30). 17 logos (Nov 30 added ABC News, PPC Land, MHD Supply Chain News, Supply Chain Channel,
  Forklift Revolution – media 3702–3706, each linked to its article, alt text set). The grid has a fixed `max-width:1180px`
  (centred, `/*mx-width*/` custom CSS) so it is the same width on every page whatever the wrapping section's width.
  New logos: square transparent WebP (~600px), logo ~85% wide, added as a copy of the last image cell. Adding a row changes
  the section's mobile height on ~70 pages – update their `/*mx-cis*/` value (scripts in `qa/scripts/media-logos/`).
- "Book A Strategy Call" buttons link to `/request-an-investment-briefing/`.

## Working safely
- Before saving a page, re-fetch it and confirm `modified` hasn't changed (the user edits in Elementor too).
- Preview drafts/changes on a temporary password-protected copy, then delete it. Clear Elementor's CSS cache after saving.

## Tracking, schema & performance (Elementor → Custom Code)
- **2910 Tracking Tags** (site-wide, head): GSC meta + GA4 `G-FDJ8VGTY39`, GTM `GTM-WNVB8TQ`, Bing UET `283014674` (same IDs as live).
  The scripts load on the visitor's first interaction or 10s after load (keeps mobile PageSpeed green) – don't revert to eager loading.
- **Test tracking (dev only):** 2910 also loads test GTM containers `GTM-KKMXLBHX` + `GTM-T4CHD883` when the hostname starts
  with `dev.` (never on the live domain – don't write the dev domain into that check, Better Search Replace would rewrite it).
  Custom Code **3018** pushes dataLayer events `phone_click`, `email_click` and `form_submission` (form_name, form_page,
  form_page_title – sent on /thank-you/). GTM import file for the test container: `Marketix-DEV-GTM-import.json`.
- **2911** site-wide schema (Corporation + LocalBusiness; the FAQPage block was removed Dec 4, copy in `qa/schema-sitewide-2911.html`)
  and **2912** homepage schema. Schema logo = `/wp-content/uploads/2026/09/marketix-digital-logo.svg` (same as Rank Math's
  Organization/publisher logo); the old `marketix-schema-logo.png` is no longer used in any schema.
- **Speed (Dec 4):** WPCode PHP snippets move jQuery to the footer (group 1, skipped in admin/Elementor preview) and make the
  single-post featured image `loading=eager`; Rank Math llms.txt module on; `.htaccess` returns a static 404 for
  `/.well-known/(ard|ai-catalog).json`. Lighthouse 13 (with the Agentic Browsing category) is the reference.
- **2914** homepage hero image preload (update it if the hero image changes). **2915** accessibility fixes (tap targets,
  loop list roles, menu-icon label, screen-reader text on "Read More").
- Elementor performance settings on: local Google Fonts, optimized image loading, lazy-load background images.
- **Mobile content-visibility** (Custom Code **2927**, head): on mobile, page sections from the 3rd onward (+ footer) get
  `content-visibility:auto` – cuts mobile TBT ~70–80%. It must stay in a **head** snippet (in body_end it does nothing).
  Excluded: `.hero-grid-overlay` sections and any section with the CSS class **`mx-no-cv`** (Digital PR "Original Research…",
  the image section of each case study), because their images/overlays hang outside the section and would be clipped.
  Give `mx-no-cv` to any new section whose content overflows it.
  Each skipped section carries its **measured mobile height** in its own Custom CSS (`/*mx-cis*/ … contain-intrinsic-size`,
  script `scratchpad/live/perf/cis.py` with heights from `scratchpad/axe/measure.js`); the 900px default is a zero-specificity
  `:where()` rule in 2927. Without accurate heights, Lighthouse's contrast check misreads backgrounds (Accessibility 97) and
  the scrollbar jumps. **Re-run measure.js + cis.py after changing a page's layout or adding sections.**
- **Accessibility checks:** `scratchpad/axe/axescan.js` (axe-core on every page, 390 + 1350px) and `axescan_cv.js`
  (`KEEPCV=1 NOSCROLL=1`, i.e. how Lighthouse sees the page). Both must report 0. Calculator HTML widgets use
  `--mx-muted:#596785`; the Technical SEO Audit "01/02/03" watermarks are CSS (`mx-deco-num mx-deco-0N`, rules in 2915);
  links inside text editors and icon-box descriptions are underlined (2915). Lighthouse cache-busting: never use `?m=` (WordPress
  month archive) – use another parameter name.
  2927 also preloads the navy hero background `marketix-bg-navy-network-v2.svg` (the LCP element on most pages).
- **Contrast (Accessibility 100):** on Light Blue / `#F7F9FF` backgrounds use `#3962DE` for blue text (not Secondary
  `#3D68EA`, 4.37:1); on blue (Secondary) panels use White text, not `white text` (80% → 3.68:1); don't use `#8FA9FF` or
  `top title` `#6188FF` on white. Heading levels must not skip (H1 → H3); footer column titles are H2.
- **Images:** all PNG/JPG images used on the site were converted to WebP (≤1600px, q80) as new media items and every
  reference was switched (originals kept in the library; map in `scratchpad/live/perf/webp_map.json`). Upload new images
  as WebP and give every featured image alt text (= post title).
- Keep PageSpeed green: upload images as WebP (featured images ≤1200px wide), give image links alt text, keep 12–14px
  labels on Light Blue sections at `#3962DE` (Secondary `#3D68EA` fails contrast there), underline inline text links.
- **WP-Optimize** (configured, settings backup exported): page cache on (24h, scheduled preload), gzip on, static file
  headers 365 days, minify on for **JS only** (HTML minify off). **Keep WP-Optimize CSS processing OFF** – its merged CSS goes stale when
  Elementor regenerates CSS (pages lost styling: giant text). **Don't enable "Defer all JS" or JS merging** – tested: it
  breaks / delays the mobile menu popup. **Always purge the WP-Optimize page cache right after clearing Elementor's CSS cache** (cached HTML keeps pointing at the deleted
  `post-<id>.css` files: pages lose their styling and scroll sideways on mobile until purged). Purge the page cache after editing pages via the REST API
  (saves in the Elementor editor purge automatically). **When editing via REST (no WP-Optimize purge available): after every
  Elementor cache clear, run `scratchpad/live/regen.py`** – it renders every page once with a cache-busting query (Elementor
  rebuilds each `post-<id>.css` under the same name the cached HTML points to) and then checks that every stylesheet the
  cached pages reference returns 200. Skipping this left Search Intelligence and SEO Agency Sydney unstyled (Nov 2026). **2927** preloads the 4 Poppins woff2 files (update if Elementor
  regenerates its local fonts).
- **Automatic page-cache purge** (Nov 27): WPCode PHP snippet "Auto Purge Page Cache" (3677, copy in `qa/wpcode-auto-purge-cache.php`).
  WP-Optimize itself only purges public posts/pages on save (the item, homepage, feeds, categories, adjacent posts) – not
  templates, header/footer, site settings, Custom Code or menus, and not /insights/ (it isn't the WP posts page). The snippet
  purges just the item + homepage (+ /insights/ and its categories for posts) on page/post saves, and the **whole** cache only
  for site-wide changes (elementor_library, elementor_snippet, wpcode, menus, Customizer, terms, Elementor CSS regeneration).
  A full purge makes WP-Optimize re-preload every page within ~1 min – that burst plus other traffic hit InMotion's process
  limit once (508, Nov 27), so avoid unnecessary full purges. **Cloudflare now caches HTML at the edge** (Dec 4, free Cache Rule
  "Cache HTML pages", Edge TTL 2h, excludes wp-admin/login/json/cron/xmlrpc, logged-in/postpass/comment cookies, preview,
  elementor and search queries) plus a rule "Cache robots and llms" (`/robots.txt`, `/llms.txt`, 1 day). **After site changes,
  purge Cloudflare (Caching → Configuration → Purge Everything)** or visitors see old HTML for up to 2h. Requests from this
  session carry the proxy's Authorization header, so they always show `cf-cache-status: BYPASS` – verify HIT in a normal browser.
  InMotion ModSecurity blocks WPCode saves containing `$GLOBALS`/`is_callable(array(…))` – keep snippets plain.
- **Wordfence (free, 9.2.1, installed Dec 10 via REST):** settings can only be changed in wp-admin (its REST config needs
  Wordfence Central). Required: IP detection = Cloudflare `CF-Connecting-IP` (otherwise it sees/blocks Cloudflare IPs),
  **keep "Disable WordPress application passwords" OFF** (this project's REST access uses an app password), low-resource
  scanning on, Live Traffic = security-only. If the WAF blocks a REST save of Elementor data, allowlist it in
  Firewall → Allowlisted URLs rather than turning the firewall off.
- **Dec 15 audit fixes:** WPCode PHP "Audit Fixes (Dec 15)" (copy `qa/wpcode-audit-fixes-dec15.php`) suffixes every form field
  ID with the form widget ID (two forms on a page no longer share IDs; Custom Code **4291** "Form ID helper" re-attaches Elementor's
  server-side field errors), self-canonicals /insights/page/N/, 301s posts requested outside /insights/, og:locale en_AU.
  Forms 1176 + 1178 have a hidden field `request` (shown in lead + confirmation emails); Custom Code 3018 fills it from
  `?request=<text>` and shows "Your request: …" above the form – the 12 case-study/report CTAs link to the briefing page with it.
  Forms inside Template widgets are cached by Elementor: after changing a form template or render filter, clear Elementor's
  cache and run `regen.py` (full), then purge WP-Optimize + Cloudflare. Admin email = hello@marketix.info. Uncategorized is noindex.
- **Server load (InMotion shared limits):** never run two crawlers at once (Screaming Frog + scripts) or crawl right after a
  full cache purge – Dec 4 a Screaming Frog crawl + an audit script + WP-Optimize's re-preload pushed cached pages to 2–7s,
  gave Screaming Frog "Connection Timeout" and 5xx errors on Elementor saves; with one crawler stopped pages were back to
  0.4s. Crawl with Screaming Frog at 1–2 threads / ~2 URLs/s and exclude `/cdn-cgi/` (Cloudflare email-protection links).
- Form leads go to **hello@marketix.info** (form templates 1176, 1178, 782, 2903, 2906, 2908), with two internal addresses in
  BCC (Email action → BCC; keep them when editing forms). Every form's actions are
  email + save-to-database + **redirect to `/thank-you/`** (page 3012, noindex, copied from live). Tracking tags load
  immediately on all `/thank-you*` pages (2910), and Custom Code 3013 fires the Meta Pixel `Lead` event + `cg_convert` on
  /thank-you/ (as on live) - keep both for conversions. Download thank-you pages: `/thank-you-tradie-download/` (3016, its
  beacon.by link is dead on live too) and `/thank-you-7-killer-ways-to-get-more-calls/` (3017, PDF in the media library;
  old `/downloads/…pdf` URL redirects to it). All three are noindex.
- **Form anti-spam (all 6 form templates):** `page_url` is a **required text field** hidden with CSS
  (`.elementor-field-group-page_url{display:none}` in 2927, head) and filled by Custom Code 3018's `fillPage()`. Bots that post
  straight to admin-ajax without running JS leave it empty and Elementor rejects them server-side. Each form also has an
  Elementor **Honeypot** field (`field_hp`). Keep both when editing or adding forms; keep 3018 loading on every page.
  **Cloudflare Turnstile** (Nov 2026): Custom Code **3525** (body_end) renders the widget into every `form.elementor-form`
  before the submit button on the visitor's first interaction (keeps PageSpeed green) and resets it after each send. The server
  check is a PHP snippet (WPCode / `elementor_pro/forms/validation`) using `MX_TURNSTILE_SECRET` from wp-config.php – never
  put the secret key in Custom Code, the repo or chat. The server check is active (Nov 25): headless/automated browsers can't get a token, so a
  successful test submission has to be done by a person in a normal browser.
- New pages need the Astra layout meta copied from an existing page (`ast-site-content-layout: full-width-container`,
  `site-sidebar-layout: no-sidebar`, `site-post-title: disabled`) or their sections render boxed.
- **Every page's contact section** (incl. the homepage) embeds the **Contact Us Form** template (1178) with a Template widget;
  each page keeps its own left-panel text. Don't put inline form widgets in contact sections.
- **404 page** = Theme Builder template **3023** ("404 Page", type error-404, condition Include → 404 Page): navy hero only
  (Error 404 label, H1, one line, Book A Strategy Call + Back to Home). Full-width CSS (`body.error404 …`) lives in 2915.
  Set Theme Builder conditions via REST `PUT elementor/v1/site-editor/templates-conditions/<id>` – that refreshes Elementor's
  conditions cache; writing `_elementor_conditions` meta (or PUT site-editor/templates/<id>) does not.
- **Category pages** (/insights/category/…) use the Theme Builder archive template **3005** (Insights hero + category pills +
  loop grid on the current query). Pill styles and the full-width fix live in Custom Code 2915. Posts per page = 9.
  **Article content styling** lives in template **2141** → Post Content widget (`a8e51b7`) → Custom CSS. It removes Astra's
  box-shadow on post `<figure>`s (images and tables) and gives figures a 32px gap; images get a light border instead.
  Paginated category pages (`/page/2/`+) canonicalise to page 1: each category has Rank Math's canonical URL set to its
  page-1 URL (term meta `rank_math_canonical_url`, set via REST `POST rankmath/v1/updateMeta`). **Set it on every new category.**
- **Permanent redirects live in `.htaccess`** (edit via Rank Math → General Settings → Edit .htaccess; back up first), above
  `# BEGIN WordPress`, copy in `qa/htaccess-marketix-rules.txt`: one-hop HTTPS + non-www (Cloudflare-safe), `/blog/` →
  `/insights/`, `/blog/<slug>` → `/insights/<slug>/` (12 articles deleted on live → `/insights/`),
  `/blog/seo-statistics-australia-2020/` → `/insights/local-seo-statistics-101/`, `/seo-agency-sydney-old/`,
  the `/+61280338464` link artifact → `/`, the old `/mt-content/…pallet_racking…pdf` and `/Terms of Service.pdf` → new PDFs.
  Targets are relative so the block works on dev and production. Don't duplicate these in Rank Math.
- Rank Math → Redirections keeps `/insights/seo-statistics-australia-2020/` → `/insights/local-seo-statistics-101/`, the
  7 Killer Ways PDF 301, and the temporary rules below. Dec 4: the two old marketix.info redirects moved from .htaccess to
  Rank Math (exact 301s: `seo-agency-sydney-old/` → `/seo-agency-sydney/`, `blog/seo-statistics-australia-2020/` →
  `/insights/local-seo-statistics-101/`); new regex 301s send 12 unmigrated old articles → `/insights/` and 4 old landing
  pages → `/`; rule 10 also covers 32 more unbuilt industry pages (current pattern in `qa/rankmath-rule10-industries-pattern.txt`).
  Rule 11 (old pages → old.marketixdigital.com.au) is shadowed by .htaccess 301s for all its paths, and its targets 404.
  Temporary **302 regex rules** for pages not yet rebuilt: the tracker's unbuilt
  service + city pages (11) → homepage; unbuilt industry pages (51, incl. eCommerce Brisbane/Melbourne, Fashion SEO) →
  `/industries/`; 19 other old pages (tradies, ad landing pages `-ga`, Central Coast, Wollongong…) → same path on
  old.marketixdigital.com.au. **When you build one of those pages, remove its path from its regex rule**, or the redirect
  hides the new page. Lists: `scratchpad/wp/v85/redirect_final.json`.
- **Link Building (3456), Local SEO (3457), Content SEO (3458)** service pages (Nov 2026): built from their Google Docs with
  `scratchpad/newpages/build.py` (parse_doc.py → clone of the Shopify SEO page layout + AI SEO process section; Local/Content
  use the Sydney case-study block). Hero form = SEO Form - General (1176). Their paths were removed from Rank Math redirect 9.
- **Industry pages** SaaS 3510 (`/industries/saas/`, child of Industries 2669) and Fashion & Apparel 3511 (`/fashion-seo/`)
  (Nov 2026): same builder as the service pages (Sydney case-study block, SEO Form - General); service-card icons come from
  the Iconify links in each doc (`scratchpad/newpages/icons/resolve_icons.py` reuses/uploads `marketix-glyph-*.svg`).
  Home Appliances 3518, Lawyers & Law Firms 3519, Business Supplies & Equipment 3520 (all under /industries/) were built
  the same way, then (Nov 19) Retirement & Aged Care 3533, Warehousing & Storage 3534, Wedding Services 3535, Fine Jewelry &
  Watches 3536, Laser Clinics 3537, Renewable Energy 3538, Cosmetic & Plastic Surgery 3539, Charities & Non-Profits 3540,
  Construction 3541, Concrete Contractors 3542. Their paths were removed from Rank Math redirect 10 (current pattern in
  `qa/rankmath-rule10-industries-pattern.txt`). Nov 22: Yacht Sales & Brokerage 3568, Asbestos Removal 3569, Yoga Studios 3570,
  CBD & Hemp Products 3571, Natural Stones & Marble 3572 (all /industries/). Nov 23: Insulation Companies 3583, Outdoor & Adventure Sports 3584
  (`outdoor-and-adventures-sports`, as in the doc), Architecture Firms 3585, Food & Beverage 3586, Dentists 3587 – their docs had no
  Iconify links, so `build.py` picks the card icon by topic (`topic_glyph`: link/technical/local/conversion/research/content). Nov 25: Office Fitout 3607,
  Agriculture 3608, Air Conditioning Contractors 3609, FMCG Brands 3610, Education & E-Learning 3611 (`live/preview.py` recreates previews). Nov 26: Funeral Services 3639,
  Pharmaceutical Companies 3640, Logistics & Supply Chain 3641. Nov 30, under Industrial Companies (2756): Conveyor Systems 3693,
  Cranes/Hoists/Lifting 3694, Forklifts & Material Handling 3695, Warehouse Automation & Robotics 3696 – their docs replace the
  6-step process with an industry section (heading, intro, 4 points): `build.py` renders it in the process-card design as a 2×2 grid. **Builder scripts are kept in
  `qa/scripts/pagebuilder/`** (README has the steps) – the scratchpad is wiped when the session environment resets.
  Known on all these pages: axe `scrollable-region-focusable` on the mobile swipe row of the 3 "Expertise" cards.
- **SEO Agency** page 3747 (`/seo-agency/`, Dec 2): standard service layout via `build.py`. Its doc has no process or My Journey
  section (row 11 = "Why Choose…") – `build.py` detects this (`NOPROC`), skips both and re-alternates backgrounds (CTA light,
  Why white, FAQ light). 12 service cards with named icons (`SERVICE_GLYPH`), two services intro paragraphs (2nd links to the
  SEO ROI calculator), FAQ heading taken from the doc. Inline links in paragraph-style headings get `/*mx-link*/` underline CSS.
- **Shoaib Mughal** page 3737 (`/about/shoaib-mughal/`, child of About 1591, Dec 1): built from its doc with
  `qa/scripts/pagebuilder/shoaib_build.py` – navy hero with his photo (media 3731) + intro (vertically centred), bio + video in
  the "Founder Video Section - Light" design (light blue section, white bordered panel; the client rejected a custom gradient
  accent – reuse existing section designs), reviews (white), CTA (light blue), Sydney case studies, Featured In The Media,
  contact ("Contact Me", form 1178, anchor `#contact`).
  The path was in Rank Math redirect 11 (old-site rule) – new pattern in `qa/rankmath-rule11-oldsite-pattern.txt` – **and** in the
  live `.htaccess` (`RewriteRule ^about/shoaib-mughal/?$ /about/`, removed from `qa/htaccess-production.txt`). When rebuilding
  an old-site page, check both Rank Math and the `.htaccess` "Marketix extra redirects" block – `.htaccess` runs first.
- **City pages** Adelaide 3475, Brisbane 3476, Canberra 3477, Darwin 3478, Gold Coast 3479, Melbourne 3480, Perth 3481 (Nov 2026):
  duplicates of SEO Agency Sydney (1295) with "Sydney" → city in all text + Rank Math meta (`scratchpad/cities/make_cities.py`).
  Deliberately still "Sydney": the award names in the FAQ ("Clutch Leader … in Sydney", "Leading SEO Agency of the Year in
  Sydney"), the office address "Sydney, Australia", and client-logo details. Rank Math redirect 9 now only covers international-seo.
- Redirect destinations are stored with the dev domain; Better Search Replace (dev → main, all tables) at launch fixes them.
- **Site icon / favicon** = `marketix-site-icon-600.png` (square 600×600 transparent M mark from the logo SVG; copies in `qa/`),
  set and **cropped** in Customize → Site Identity → Site Icon, so WordPress generates `cropped-…-32x32/180/192/270` files.
  An exactly 512×512 image (or setting `site_icon` via REST) skips the crop, and the tags then point at 150/300px files labelled 32/192. Google needs a **square** icon ≥48px – the old 158×135
  `favicon-updated.png` (37) was ignored, so search results kept the old site's icon.
- Schema logo: `marketix-digital-logo.svg` (Dec 4; previously media 2995 `marketix-schema-logo.png`).
