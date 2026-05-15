"""LLM-authored comp brief, with offline fallback."""

from __future__ import annotations

import os
from dataclasses import dataclass

from .schema import CompPack

try:
    from dotenv import load_dotenv
    load_dotenv()
except Exception:
    pass


@dataclass
class Brief:
    title: str
    body_markdown: str


def offline_brief(pack: CompPack) -> Brief:
    body = "# Peer Comp Brief\n\n## Latest-quarter snapshot\n\n"
    body += "| Ticker | Revenue | GM | OM | FCF |\n|---|---:|---:|---:|---:|\n"
    for p in pack.peers:
        if not p.series:
            continue
        k = p.series[-1]
        body += (f"| {k.ticker} | ${k.revenue:,.0f} | {k.gross_margin:.1%} | "
                 f"{k.op_margin:.1%} | ${k.fcf:,.0f} |\n")
    body += "\n## Medians\n\n"
    for k, v in pack.medians.items():
        body += f"- **{k}**: {v:,.2f}\n"
    body += "\n## YoY revenue movers\n\n"
    movers = [d for d in pack.deltas if d.revenue_yoy is not None]
    movers.sort(key=lambda d: -(d.revenue_yoy or 0))
    for d in movers[:5]:
        body += f"- {d.ticker} {d.period}: {d.revenue_yoy:+.1%} YoY\n"
    return Brief(title="Peer Comp Brief", body_markdown=body)


def author_comp_brief(pack: CompPack) -> Brief:
    if not os.getenv("OPENAI_API_KEY") and not os.getenv("ANTHROPIC_API_KEY"):
        return offline_brief(pack)
    from openai import OpenAI
    client = OpenAI()
    facts = offline_brief(pack).body_markdown
    r = client.chat.completions.create(
        model=os.getenv("LLM_MODEL", "gpt-4o-mini"),
        messages=[
            {"role": "system", "content": "You are an equity analyst writing a peer comp brief."},
            {"role": "user", "content": f"Author a tight 1-page brief from these facts.\n\n{facts}"},
        ],
    )
    return Brief(title="Peer Comp Brief",
                 body_markdown=r.choices[0].message.content or facts)
