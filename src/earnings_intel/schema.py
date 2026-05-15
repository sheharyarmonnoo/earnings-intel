"""Schemas for KPIs, deltas, peer companies, and the comp pack."""

from __future__ import annotations

from pydantic import BaseModel, Field, field_validator


class KPI(BaseModel):
    ticker: str
    period: str
    revenue: float = Field(ge=0)
    gross_profit: float
    operating_income: float
    net_income: float
    fcf: float

    @property
    def gross_margin(self) -> float:
        return self.gross_profit / self.revenue if self.revenue else 0.0

    @property
    def op_margin(self) -> float:
        return self.operating_income / self.revenue if self.revenue else 0.0

    @field_validator("period")
    @classmethod
    def _period_format(cls, v: str) -> str:
        if not (len(v) == 6 and v[:4].isdigit() and v[4] == "Q" and v[5].isdigit()):
            raise ValueError(f"period must look like '2026Q1', got {v!r}")
        return v


class PeerCompany(BaseModel):
    ticker: str
    name: str
    series: list[KPI]


class KPIDeltas(BaseModel):
    ticker: str
    period: str
    revenue_qoq: float | None = None
    revenue_yoy: float | None = None
    op_margin_qoq: float | None = None
    op_margin_yoy: float | None = None


class CompPack(BaseModel):
    peers: list[PeerCompany]
    deltas: list[KPIDeltas]
    medians: dict[str, float]
