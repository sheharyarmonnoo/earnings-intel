"""Deterministic tests for the comp engine."""

import json
from pathlib import Path

import pytest

from earnings_intel import (
    PeerCompany,
    build_comp_pack,
    compute_qoq_yoy,
    normalize_peers,
    offline_brief,
)
from earnings_intel.schema import KPI

SAMPLE = Path(__file__).resolve().parents[1] / "examples" / "peers.json"


@pytest.fixture()
def peers():
    raw = json.loads(SAMPLE.read_text(encoding="utf-8"))
    return [PeerCompany.model_validate(p) for p in raw["peers"]]


def test_kpi_validates_period_format():
    with pytest.raises(ValueError):
        KPI(ticker="X", period="2026-01", revenue=1, gross_profit=1,
            operating_income=1, net_income=1, fcf=1)


def test_yoy_revenue_growth_positive_for_aapl(peers):
    aapl = next(p for p in peers if p.ticker == "AAPL")
    deltas = compute_qoq_yoy(aapl.series)
    yoy_2026q1 = next(d for d in deltas if d.period == "2026Q1")
    assert yoy_2026q1.revenue_yoy is not None
    assert yoy_2026q1.revenue_yoy > 0


def test_median_revenue_lies_between_peers(peers):
    medians = normalize_peers(peers)
    revenues = sorted(p.series[-1].revenue for p in peers)
    assert revenues[0] <= medians["median_revenue"] <= revenues[-1]


def test_comp_pack_has_one_delta_per_peer_period(peers):
    pack = build_comp_pack(peers)
    expected = sum(len(p.series) for p in peers)
    assert len(pack.deltas) == expected


def test_offline_brief_lists_all_peers(peers):
    pack = build_comp_pack(peers)
    body = offline_brief(pack).body_markdown
    for p in peers:
        assert p.ticker in body
