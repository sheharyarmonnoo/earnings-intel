"""Earnings Intel — filings/transcripts → KPI extraction + peer comp pack."""

from .agent import author_comp_brief, offline_brief
from .core import build_comp_pack, compute_qoq_yoy, normalize_peers
from .schema import CompPack, KPI, KPIDeltas, PeerCompany

__version__ = "0.1.0"

__all__ = [
    "KPI", "PeerCompany", "KPIDeltas", "CompPack",
    "compute_qoq_yoy", "normalize_peers", "build_comp_pack",
    "author_comp_brief", "offline_brief",
]
