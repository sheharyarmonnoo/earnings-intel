"""CLI: python -m earnings_intel examples/peers.json"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .agent import offline_brief
from .core import build_comp_pack
from .schema import PeerCompany


def main() -> int:
    ap = argparse.ArgumentParser(prog="earnings-intel")
    ap.add_argument("inputs", type=Path)
    ap.add_argument("--out", type=Path, default=Path("out"))
    args = ap.parse_args()

    raw = json.loads(args.inputs.read_text(encoding="utf-8"))
    peers = [PeerCompany.model_validate(p) for p in raw["peers"]]
    pack = build_comp_pack(peers)

    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / "comp_pack.json").write_text(pack.model_dump_json(indent=2), encoding="utf-8")
    (args.out / "comp_brief.md").write_text(offline_brief(pack).body_markdown, encoding="utf-8")

    print(f"Peers analyzed : {len(pack.peers)}")
    print(f"Periods covered: {sum(len(p.series) for p in pack.peers)}")
    print(f"Median revenue : ${pack.medians.get('median_revenue', 0):,.0f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
