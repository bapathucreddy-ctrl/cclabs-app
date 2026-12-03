# CC Creative Labs: SEO and reach plan

Goal: get strong search visibility and reach on a budget of a few hundred dollars a month (about ₹10,000 to ₹25,000).

Expect Google rankings to start moving in 2–3 months. Real organic traffic usually takes 4–6 months. Social and YouTube reach can start in the first week.

---

## 1. Already built into the site

Every page (`python build.py` regenerates all of it):

- A keyword-focused title (under 60 characters) and meta description (under 160).
- A canonical URL on `https://cclabs.space`. Change `SITE` in `build.py` if the domain is different.
- Open Graph and X/Twitter cards, each with its own 1200×630 share image in `assets/og/`. `python make_og.py` regenerates them.
- Structured data (JSON-LD) that Google, Bing and AI search engines read:
  - Home: `Organization` and `WebSite`.
  - PREVIS, AIVS, AFX and Film OS: `SoftwareApplication`.
  - AIVS: `VideoObject`, so the AI film can appear in Google Video results.
  - SaaS and Consultancy: `Service` (three each).
  - Every page with questions: `FAQPage`.
  - Every inner page: `BreadcrumbList`.
- `sitemap.xml` with image and video entries, and `robots.txt` pointing to it.
- `llms.txt`, a plain-text summary that AI assistants (ChatGPT search, Perplexity, Gemini) can read when they cite you.
- A `noindex` tag on the 404 page, one `<h1>` per page, alt text on images, clean URLs and fast static hosting.
- **Local signals for Hyderabad and Bengaluru:** `areaServed` in the structured data, the cities in the SaaS and Consultancy titles, and a city line in the footer.
- **Instagram** (`@cclabs.space`) linked in the footer and menu, and listed in `sameAs` so Google ties it to the brand.
- **Six free template pages** under `/templates/`, each with a real download (Excel, PDF or Word), a preview, steps, FAQs and `DigitalDocument` schema.
- **The `/ai-filmmaking/` guide**, an `Article` pillar page covering AI pre-production, AI video and AI VFX that links to every product and template.

---

## 2. Launch checklist (one time, free, about 2 hours)

1. **Deploy to Firebase and connect `cclabs.space`.** Use Firebase Hosting, then Add custom domain. Also redirect `www.cclabs.space` to `cclabs.space`.
2. **Google Search Console** (search.google.com/search-console):
   - Add the domain property and verify it with the DNS TXT record.
   - Submit `https://cclabs.space/sitemap.xml`.
   - Use URL Inspection, then Request indexing, for the home, PREVIS, AIVS and Consultancy pages.
3. **Bing Webmaster Tools.** Import the site from Search Console in one click. Bing also feeds ChatGPT search, Copilot and DuckDuckGo, so this is cheap reach.
4. **Google Business Profile.** Create it as a service-area business (the address can stay hidden), with the categories "Software company" and "Career counselor". It brings in local "near me" searches for app development and resume writing.
5. **Profiles on every channel, with the same name, logo and description:** LinkedIn company page, YouTube, Instagram and X. Send me the URLs and I'll add them to the site's structured data, which helps Google connect them as one brand.

---

## 3. Keywords each page targets

These are low-competition, long-tail phrases a small site can actually win, rather than "AI video", which only giants rank for.

| Page | Primary | Secondary |
|---|---|---|
| `/previs/` | AI pre-production software | AI storyboard generator, AI shot list generator, script breakdown software, call sheet generator, AI previs |
| `/film-os/` | AI filmmaking software | AI tools for filmmakers, film production management AI, script to storyboard AI |
| `/aivs/` | AI virtual studio | AI video generation for films, AI generated short film, consistent character AI video |
| `/afx/` | AI VFX for filmmakers | AI visual effects software, AI VFX tool for indie films |
| `/saas/` | app development and maintenance | website development and maintenance company, app maintenance services India |
| `/consultancy/` | resume writing service in Hyderabad / Bengaluru | job application service, apply to 100 jobs a day, interview preparation coaching |
| `/ai-filmmaking/` | AI filmmaking | AI in film production, AI pre-production, AI video for films, AI VFX workflow |
| `/templates/...` | call sheet template, shot list template, storyboard template | script breakdown sheet, film budget template, ATS resume template |

Regional language versions (Telugu, Hindi and Tamil film industries) are a strong niche later. The search volume is real and the competition is almost zero.

---

## 4. Biggest reach lever: free templates and posts (about 2 hours a week)

**Done:** the six templates and the AI filmmaking guide are live (19 pages in all). Keep adding 2 useful pages a month, starting with the post ideas below.

**Free downloadable templates.** These phrases get thousands of searches a month and naturally earn backlinks from film schools and forums:

- Call sheet template (PDF/Excel)
- Shot list template
- Storyboard template
- Script breakdown sheet template
- Film budget template
- ATS-friendly resume template (feeds the Consultancy side)

Each template page shows a "made with CC PREVIS" sample next to the download, and ends with a call to book a demo.

**Twelve post ideas, two a month:**

1. How to break down a script for production (with a free sheet)
2. Storyboard vs shot list vs previs: what each is for
3. How AI pre-production cuts shoot days: a scene 39 case study
4. Making a 3-minute film with AI: what worked and what didn't (embed the AIVS film)
5. Keeping characters consistent across AI-generated shots
6. Planning VFX before the shoot: a VFX breakdown example (shot 2J)
7. How to make a call sheet, with the free template
8. Budgeting an indie film scene by scene
9. App maintenance: what it costs and what's included
10. Website vs app: what a small business needs first
11. How to pass ATS resume screening, with before-and-after examples
12. How we apply to 100 jobs a day without spamming

---

## 5. Off-site reach (mostly free)

- **YouTube** is the second-biggest search engine:
  - Upload the AIVS film as "AI generated short film made with CC AIVS".
  - Add a storyboard-to-film comparison and 30-second Shorts of each storyboard frame becoming footage.
  - Put the site link in the first line of each description.
- **Instagram and YouTube Shorts:** before-and-after posts (storyboard to final frame), three a week. Filmmaking content travels well.
- **AI directories** (one-time backlinks and steady traffic): There's An AI For That, Futurepedia, Toolify, AI Tool Hunt, Product Hunt (plan a launch day), and G2 and Capterra once you have users.
- **Agency directories** for the SaaS side: Clutch, GoodFirms, DesignRush. Ask The Vivaha Stories and Artist Now for reviews there.
- **Communities:** r/Filmmakers, r/editors and No Film School forums. Answer questions and share the free templates, not ads.
- **Partners:** offer film schools and film clubs free PREVIS sample books for student projects, which earns `.edu` links. Also ask The Vivaha Stories and Artist Now to add a "Built by CC Creative Labs" footer link.

---

## 6. Paid budget, about $200 a month (₹16,000)

| Channel | Monthly | Why |
|---|---|---|
| YouTube in-stream ads with the AIVS film, targeted to filmmaking interests | $60 | Views cost about $0.01–0.03, so this buys roughly 3,000–6,000 targeted views |
| Instagram/Facebook Reels boost of the best organic post each week | $60 | Cheapest reach for creative audiences |
| Google Search ads on exact high-intent terms ("resume writing service", "AI storyboard generator", "app maintenance services") | $70 | Leads now while SEO ramps up, and shows which keywords convert |
| Tools: Plausible analytics, or GA4 for free, behind the existing cookie banner | $0–10 | Measure what works |

Scale up whichever channel produces enquiries and cut the others after 60 days. With $100 a month, keep only the YouTube and Reels lines. With $300, add a Google Ads line for the Film OS.

---

## 7. First 90 days

| Weeks | Do |
|---|---|
| 1 | Deploy, connect the domain, Search Console, Bing, Business Profile, social profiles, upload the YouTube film |
| 2–4 | Six directory listings, first two templates (call sheet and shot list), start the $200 ads mix |
| 5–8 | Two posts a month, Product Hunt launch, ask both clients for a footer link and a review |
| 9–12 | Check Search Console for keywords on page 2 (positions 11–20) and improve those pages first, then add the next templates |

**Track monthly:** Search Console impressions and clicks, the keywords ranked in the top 20, contact form enquiries, YouTube views, and cost per enquiry.

---

## 8. What I need from you

- **Domain:** `cclabs.space` (confirmed).
- **Location:** Hyderabad and Bengaluru (added). Create the Google Business Profile with both cities as service areas.
- **Social profiles:** Instagram added. Send the LinkedIn and YouTube URLs when they exist.
- **The confidential PREVIS PDF:** it is excluded from hosting. The sample page images on `/previs/` are public. Confirm that is OK before launch.
