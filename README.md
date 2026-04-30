# fiverr-gig-package

Productized-service gig templates for Fiverr / Upwork. Each template
maps to a product in this monorepo, so the per-order work is mostly
automated. You sit on top of the queue.

## How this packages your other products into income

| Gig | Backed by product | Per-order margin |
|-----|-------------------|------------------|
| AI audiobook narration | audiobook-factory (#28) | ~95% |
| 50 Etsy listings | etsy-printables (#26) | ~99% |
| Shopify product rewrite | dropship-launcher (#36) | ~95% |
| LinkedIn ghostwriting | linkedin-engine (#25) | ~98% |
| 10 KDP journals | kdp-factory (#21) | ~99% |
| Competitive-intel brief | competitor-matrix + brand-monitor | ~90% |

## Why this is the right wrapper for the catalog

- Fiverr/Upwork already has the BUYERS for these services
- Productized pricing avoids hourly-billing trap
- The underlying product handles 80-95% of the actual work
- You handle 5-20% (intake, QA, delivery)

## Run

```powershell
cd C:\openclaw-products\fiverr-gig-package
python -m venv .venv
.\.venv\Scripts\activate
pip install -e .

gig list
gig show ai_audiobook_30k_words
```

## Roadmap
- [ ] Auto-customize the gig description per buyer message (Qwen)
- [ ] Order intake → automated delivery pipeline
- [ ] More gig templates: voice agent setup, KDP cover design, etc.
- [ ] Cross-platform listing (Fiverr + Upwork + Toptal + Contra)
