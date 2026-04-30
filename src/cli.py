"""fiverr-gig-package CLI."""

from __future__ import annotations

import click

from .templates import TEMPLATES


@click.group()
def cli() -> None:
    """Productized-service gig templates."""


@cli.command(name="list")
def list_templates() -> None:
    for slug, t in TEMPLATES.items():
        click.echo(f"  {slug:35s}  {t.short_pitch}")


@cli.command()
@click.argument("slug")
def show(slug: str) -> None:
    if slug not in TEMPLATES:
        click.echo(f"unknown template: {slug}", err=True)
        raise SystemExit(1)
    t = TEMPLATES[slug]
    click.echo(f"# {t.title_formula}\n")
    click.echo(f"_{t.short_pitch}_\n")
    click.echo(f"**Backed by:** {t.automation_hint}\n")
    click.echo("## Tiers\n")
    for tier in t.tiers:
        click.echo(f"### {tier.name} — ${tier.price_usd} ({tier.delivery_days}-day delivery)")
        for d in tier.deliverables:
            click.echo(f"  - {d}")
        click.echo(f"  Revisions: {tier.revisions}\n")
    click.echo("## Sample 'About this gig'\n")
    click.echo(t.sample_description)
    click.echo(f"\n## Keywords\n{', '.join(t.keywords)}")


if __name__ == "__main__":
    cli()
