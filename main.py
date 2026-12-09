"""Write one short plan for making $1,000 in the first week with an AI agent.

The plan is embedded as a constant and written verbatim to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR). Stdlib only, no network,
deterministic.
"""

import os
from pathlib import Path

ENTRY = (
    "Sell one thing to one buyer: an AI receptionist for dental clinics "
    "losing patients to missed calls.\n"
    "Day 1: your agent finds 40 clinics on Google Maps and lists the "
    "ones with no online booking.\n"
    "Day 2: it writes 40 emails, one per clinic, naming the owner and "
    "the missed-call problem, offering a $260 setup: an AI that texts "
    "missed callers back in 60 seconds and books them in.\n"
    "Days 3-4: send all 40. Expect 30 ignored, 4 no's, 6 replies. The "
    "agent builds a demo for each reply from that clinic's real services "
    "and prices. Startup cost: $0, free tiers only.\n"
    "Days 5-6: run a 15-minute demo each and close 4 of the 6 at $260.\n"
    "Day 7: collect by Stripe link before setup. 4 x $260 = $1,040; "
    "Stripe takes about 2.9% plus $0.30 per payment ($31), so $1,009 "
    "lands inside seven days.\n"
    "Start now: ask your agent to find 40 Austin dental clinics with no "
    "online booking and list each owner's email."
)


def resolve_output_dir() -> Path:
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR")
    repo_root = Path(__file__).resolve().parent
    if not raw:
        return repo_root / "out"
    p = Path(raw)
    if p.is_absolute():
        return p
    return repo_root / p


def main() -> None:
    out_dir = resolve_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
