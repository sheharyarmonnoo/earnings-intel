"""KPI math + peer normalization. No network calls."""

from __future__ import annotations

from statistics import median

from .schema import KPI, CompPack, KPIDeltas, PeerCompany


def _prev_q(period: str) -> str:
    y, q = int(period[:4]), int(period[5])
    return f"{y-1}Q4" if q == 1 else f"{y}Q{q-1}"


def _prev_y(period: str) -> str:
    return f"{int(period[:4])-1}Q{period[5]}"


def compute_qoq_yoy(series: list[KPI]) -> list[KPIDeltas]:
    by_period = {k.period: k for k in series}
    deltas = []
    for k in series:
        d = KPIDeltas(ticker=k.ticker, period=k.period)
        prev_q = by_period.get(_prev_q(k.period))
        prev_y = by_period.get(_prev_y(k.period))
        if prev_q and prev_q.revenue:
            d.revenue_qoq = k.revenue / prev_q.revenue - 1
            d.op_margin_qoq = k.op_margin - prev_q.op_margin
        if prev_y and prev_y.revenue:
            d.revenue_yoy = k.revenue / prev_y.revenue - 1
            d.op_margin_yoy = k.op_margin - prev_y.op_margin
        deltas.append(d)
    return deltas


def normalize_peers(peers: list[PeerCompany]) -> dict[str, float]:
    latest = [p.series[-1] for p in peers if p.series]
    if not latest:
        return {}
    return {
        "median_revenue": median(k.revenue for k in latest),
        "median_gross_margin": median(k.gross_margin for k in latest),
        "median_op_margin": median(k.op_margin for k in latest),
        "median_fcf_margin": median((k.fcf / k.revenue) for k in latest if k.revenue),
    }


def build_comp_pack(peers: list[PeerCompany]) -> CompPack:
    deltas: list[KPIDeltas] = []
    for p in peers:
        deltas.extend(compute_qoq_yoy(p.series))
    return CompPack(peers=peers, deltas=deltas, medians=normalize_peers(peers))
