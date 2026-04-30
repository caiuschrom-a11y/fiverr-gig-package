"""Productized-service gig templates.

Each template defines:
- Title formula
- 3-tier pricing (basic / standard / premium)
- Deliverables per tier
- Sample 'About this gig' description
- Automation hint (which other product in this monorepo backstops the work)
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class GigTier:
    name: str            # basic / standard / premium
    price_usd: int
    delivery_days: int
    deliverables: list[str]
    revisions: int


@dataclass
class GigTemplate:
    slug: str
    title_formula: str
    short_pitch: str
    tiers: list[GigTier]
    automation_hint: str  # which monorepo product backstops the work
    sample_description: str
    keywords: list[str] = field(default_factory=list)


TEMPLATES: dict[str, GigTemplate] = {
    "ai_audiobook_30k_words": GigTemplate(
        slug="ai_audiobook_30k_words",
        title_formula="I will narrate your book as a professional AI audiobook (30K words)",
        short_pitch="ElevenLabs-quality narration, ACX-spec MP3 chapters, 7-day turnaround.",
        tiers=[
            GigTier("Basic", 99, 7, ["Up to 30K words narrated", "MP3 per chapter", "Single voice"], 1),
            GigTier("Standard", 249, 5, ["Up to 60K words", "MP3 + WAV", "Voice options", "Soft music intro"], 2),
            GigTier("Premium", 599, 7, ["Up to 100K words", "Multi-voice (chars)", "Mastering to ACX spec"], 3),
        ],
        automation_hint="Backed by audiobook-factory (#28)",
        sample_description=(
            "Hi! I narrate full-length books using premium AI voices that sound human. "
            "Ideal for indie authors who want their KDP / Wattpad book on Audible / "
            "Findaway without paying $1500-3000 to a human narrator. ACX-spec output, "
            "fast turnaround, full revisions."
        ),
        keywords=["audiobook", "narration", "elevenlabs", "ACX", "self-publish"],
    ),
    "etsy_listing_pack": GigTemplate(
        slug="etsy_listing_pack",
        title_formula="I will write 50 SEO-optimized Etsy listings for your printables shop",
        short_pitch="Title + description + 13 tags + image-prompt per listing.",
        tiers=[
            GigTier("Basic", 49, 5, ["50 listings", "Titles + descriptions + tags"], 1),
            GigTier("Standard", 99, 3, ["100 listings", "+ Midjourney prompts", "+ category mapping"], 2),
            GigTier("Premium", 199, 4, ["200 listings", "+ mockup brief", "+ keyword research report"], 3),
        ],
        automation_hint="Backed by etsy-printables (#26)",
        sample_description=(
            "I'll write 50 Etsy listings for your printables shop. Each: SEO title (140 char), "
            "benefit-led description, 13 tags maxed at 20 chars, materials, primary color, "
            "AND a Midjourney prompt for the listing photo. 5-day delivery."
        ),
        keywords=["etsy", "printables", "listings", "SEO", "midjourney"],
    ),
    "shopify_product_descriptions": GigTemplate(
        slug="shopify_product_descriptions",
        title_formula="I will rewrite your AliExpress product descriptions into pro Shopify listings (50 SKUs)",
        short_pitch="Strip broken-English copy. Add benefits, lifestyle image prompts, SEO keywords.",
        tiers=[
            GigTier("Basic", 79, 5, ["50 SKUs", "Title + bullets + description"], 1),
            GigTier("Standard", 149, 3, ["100 SKUs", "+ lifestyle image prompts", "+ keyword research"], 2),
            GigTier("Premium", 299, 5, ["200 SKUs", "+ TikTok Shop variant", "+ Pinterest pin captions"], 3),
        ],
        automation_hint="Backed by dropship-launcher (#36) + pinterest-factory (#33)",
        sample_description=(
            "Stop pasting AliExpress titles into Shopify. I rewrite into clean, "
            "benefit-led copy with lifestyle photo prompts. 50 SKUs in 5 days."
        ),
        keywords=["shopify", "dropship", "product descriptions", "ecommerce"],
    ),
    "linkedin_ghostwriting_month": GigTemplate(
        slug="linkedin_ghostwriting_month",
        title_formula="I will ghostwrite 16 LinkedIn posts in your voice for the month",
        short_pitch="Voice-locked. Hook-first. No 'rockstar' / 'synergy'.",
        tiers=[
            GigTier("Basic", 199, 7, ["16 posts (4/week)", "Plain voice match"], 1),
            GigTier("Standard", 399, 7, ["20 posts", "Style-example voice match", "Engagement-bait variants"], 2),
            GigTier("Premium", 999, 7, ["20 posts", "+ comment replies pre-written", "+ DM swipe file"], 2),
        ],
        automation_hint="Backed by linkedin-engine (#25)",
        sample_description=(
            "I write LinkedIn posts in YOUR voice (not ChatGPT's). 5+ style examples up "
            "front; banned phrases enforced; hooks that earn the click."
        ),
        keywords=["linkedin", "ghostwriting", "B2B"],
    ),
    "kdp_journal_pack": GigTemplate(
        slug="kdp_journal_pack",
        title_formula="I will produce 10 ready-to-publish KDP low-content journals",
        short_pitch="120-page journal interiors with prompts. Covers up to you.",
        tiers=[
            GigTier("Basic", 59, 5, ["3 journals", "120 pages each", "Prompt + lined pages"], 1),
            GigTier("Standard", 149, 5, ["10 journals", "Themed niches", "KDP metadata draft"], 2),
            GigTier("Premium", 399, 7, ["25 journals", "Multi-pen-name plan", "Cover briefs included"], 3),
        ],
        automation_hint="Backed by kdp-factory (#21)",
        sample_description=(
            "Skip the months of formatting. I deliver 10 KDP-ready journal interiors "
            "(PDF, 6x9, 120pg) on the niche you choose. You handle the cover + upload."
        ),
        keywords=["KDP", "journal", "low-content", "self-publish"],
    ),
    "company_research_brief": GigTemplate(
        slug="company_research_brief",
        title_formula="I will deliver a 10-page competitive intelligence brief on any company",
        short_pitch="Pricing, features, customer reviews, hiring trends, recent funding.",
        tiers=[
            GigTier("Basic", 99, 3, ["1 company brief", "5-7 pages"], 1),
            GigTier("Standard", 249, 3, ["1 company brief", "10-15 pages", "+ market context"], 2),
            GigTier("Premium", 599, 5, ["1 company + 3 competitors", "30+ pages, board-ready"], 2),
        ],
        automation_hint="Backed by competitor-matrix (#70) + brand-monitor (#10)",
        sample_description=(
            "Comprehensive 10-page company research brief: pricing teardown, feature matrix, "
            "customer-review themes, hiring patterns, recent funding, public-news timeline."
        ),
        keywords=["competitive intel", "research", "report"],
    ),
}
