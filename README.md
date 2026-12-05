# GEO Starter Kit (Generative Engine Optimization)

Open-source templates and CLI audit tool to help businesses appear in and get recommended by **ChatGPT Search**, **Google Gemini**, **Google AI Overviews**, **Perplexity AI**, and **Claude**.

Maintained by **[Sawwikly](https://sawwikly.com/en/services/geo)** — Bilingual (English & Arabic) SEO & GEO Agency.

> **Want a 5-second browser scan without installing anything?**
> Run the free live scanner at **[sawwikly.com/en/ai-visibility-checker](https://sawwikly.com/en/ai-visibility-checker)** ([النسخة العربية](https://sawwikly.com/ar/ai-visibility-checker)).

---

## What's Inside

| File | Purpose |
| --- | --- |
| [`robots-ai-allow.txt`](./robots-ai-allow.txt) | Drop-in `robots.txt` rules explicitly welcoming `OAI-SearchBot`, `GPTBot`, `Google-Extended`, `PerplexityBot`, and `Claude-SearchBot` |
| [`llms.txt`](./llms.txt) | Clean Markdown `/llms.txt` business manifest template for AI crawlers and agents |
| [`schema-local-business-geo.json`](./schema-local-business-geo.json) | Production-ready `Organization` + `LocalBusiness` + `Service` + `sameAs` JSON-LD template |
| [`schema-faq-geo.json`](./schema-faq-geo.json) | `FAQPage` JSON-LD template for answer-first buyer questions |
| [`geo-audit-cli.py`](./geo-audit-cli.py) | Zero-dependency Python 3 CLI script to audit any website's AI crawler access, `/llms.txt`, JSON-LD schemas, and SSR readability |

---

## Quick Start (15 Minutes)

### 1. Audit your current website
Run the zero-dependency CLI script (Python 3.9+):
```bash
python geo-audit-cli.py https://yourdomain.com
```
Or run the free web scanner + custom ChatGPT/Perplexity prompt tester at **[sawwikly.com/en/ai-visibility-checker](https://sawwikly.com/en/ai-visibility-checker)**.

### 2. Unblock AI Search Crawlers (`robots.txt`)
Copy the AI user-agent directives from [`robots-ai-allow.txt`](./robots-ai-allow.txt) into your site's `/robots.txt` file. Many Cloudflare/CDN defaults silently block `OAI-SearchBot` and `PerplexityBot`, preventing ChatGPT and Perplexity from citing your pages.

### 3. Publish `/llms.txt`
Customize [`llms.txt`](./llms.txt) with your company's factual summary, core services, cities/countries served, case studies, and contact details, then upload it to `https://yourdomain.com/llms.txt`.

### 4. Deploy Entity & FAQ JSON-LD Schema
Insert [`schema-local-business-geo.json`](./schema-local-business-geo.json) in your site `<head>` and [`schema-faq-geo.json`](./schema-faq-geo.json) on commercial service pages. Make sure your `sameAs` links point to your verified Google Business Profile, LinkedIn, Clutch, Crunchbase, and social profiles.

### 5. Build Off-Site Citation Consensus
AI assistants cross-check your website against third-party sources before recommending your business. Ensure identical Name, Address, Phone (NAP), and service positioning across:
- Google Business Profile + detailed client reviews
- Industry directories (Clutch, Sortlist, GoodFirms, Crunchbase, G2, Capterra)
- LinkedIn Company Page & Wikidata
- Real discussions & guides on Reddit, GitHub, and industry publications

---

## Full Guides & Resources
- **[How to Make Your Business Appear on ChatGPT, Gemini & Perplexity (Complete Checklist)](https://sawwikly.com/en/blog/appear-on-chatgpt-gemini-geo-guide)**
- **[Free AI Visibility & GEO Readiness Checker](https://sawwikly.com/en/ai-visibility-checker)**
- **[Done-For-You Bilingual GEO Services](https://sawwikly.com/en/services/geo)**

## License
MIT License — free to use, modify, and share.
