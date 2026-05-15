<p align="center">
  <img src=".github/assets/hero.svg" alt="Earnings Intel" width="100%"/>
</p>

<p align="center">
  <a href="https://github.com/sheharyarmonnoo/earnings-intel/actions/workflows/ci.yml"><img alt="ci" src="https://img.shields.io/github/actions/workflow/status/sheharyarmonnoo/earnings-intel/ci.yml?branch=main&style=for-the-badge&label=CI&color=0a0a0a"></a>
  <a href="LICENSE"><img alt="license" src="https://img.shields.io/badge/LICENSE-MIT-ff4d2e?style=for-the-badge"></a>
  <img alt="python" src="https://img.shields.io/badge/PYTHON-3.11%2B-0a0a0a?style=for-the-badge">
  <a href="https://p-portfolio-sigma.vercel.app"><img alt="made by" src="https://img.shields.io/badge/MADE%20BY-SHEHARYAR%20MONNOO-0a0a0a?style=for-the-badge"></a>
</p>

<h1 align="center">Earnings Intel</h1>

<p align="center"><strong>10-K / 10-Q / 8-K + transcripts → KPI extraction + peer comp pack.</strong></p>

<p align="center">
  <code>finance-ai-labs</code> &middot; <code>FP&A · Investor relations</code>
</p>

---

## The problem

> Peer comp packs get rebuilt every quarter. Same companies, same KPIs, same hand-extraction from PDFs.
> Agents can read filings consistently. Humans should be reviewing, not extracting.

## What it does

- SEC EDGAR fetch for 10-K / 10-Q / 8-K
- Earnings transcript ingest
- KPI extraction with pydantic schema (revenue, gross margin, segment splits)
- Quarter-over-quarter and year-over-year deltas
- Peer set normalization to a common chart
- Agent-authored 1-page comp brief

## Architecture

```mermaid
flowchart LR
  E[EDGAR / IR site] --> F[Fetcher]
  T[Transcript] --> F
  F --> X[Extractor agent]
  X --> S[(KPI store)]
  S --> N[Peer normalizer]
  N --> AGT[Comp brief agent]
```

## Quickstart

```bash
git clone https://github.com/sheharyarmonnoo/earnings-intel.git
cd earnings-intel && pip install -e ".[dev]"
python -m earnings_intel --peers AAPL,MSFT,GOOG
```

Set your LLM key in `.env`:

```bash
cp .env.example .env
# OPENAI_API_KEY=sk-...    (or ANTHROPIC_API_KEY)
```

## Sample output

See [`examples/`](examples/) for sample inputs and expected outputs. Run:

```bash
python -m earnings_intel examples/sample.json
```

## Project layout

```
src/earnings_intel/        package
examples/            sample inputs + expected outputs
tests/               pytest
docs/                deeper notes
.github/             CI + assets
```

## Roadmap

- [ ] Multi-tenant input adapters
- [ ] Provider-agnostic prompt registry
- [ ] Streamlit dashboard
- [ ] Audit-trail export

## Why this exists

This repo is part of [`finance-ai-labs`](https://github.com/sheharyarmonnoo/finance-ai-labs) — a set of agentic-AI products
covering the workflows a PE-backed CFO actually owns: M&A underwriting, GL automation, payor analytics, covenant
compliance, 13-week cash, board reporting, and the rest of the operating cadence. The agents do the mechanics. The CFO
keeps the judgment.

## Built by

[**Sheharyar Monnoo**](https://p-portfolio-sigma.vercel.app) — Director of Finance at a PE-backed healthcare platform.
Building the finance operating system for the next-decade CFO.

[Portfolio](https://p-portfolio-sigma.vercel.app) · [LinkedIn](https://www.linkedin.com/in/sheharyarm/) · [Book a call](https://p-portfolio-sigma.vercel.app)

---

<p align="center"><sub>MIT licensed · Built with pydantic, openpyxl, and a homegrown agentic loop — no framework magic.</sub></p>
