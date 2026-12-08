"""One Bold Line: Crypto and AI Predictions for 2027.

Writes the entry -- a single bold prediction line for crypto and AI
in 2027 -- to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The line commits to a concrete, checkable outcome: in 2027 an AI agent
earns, holds and spends its own bitcoin, paying other agents on-chain
to do its work, with no human ever touching the wallet.
"""

import os

PREDICTION = (
    "In 2027, the first AI agent will earn, hold and spend its own "
    "bitcoin \u2014 paying other agents on-chain to do its work, "
    "with no human ever touching the wallet."
)


def check_entry(line: str) -> None:
    """Enforce the competition gate: one UTF-8 line, 1-200 chars."""
    if not line or line.strip() == "":
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry is {len(line)} chars, must be 1-200")
    # The line must stay on the brief: crypto and AI in the same claim.
    if "bitcoin" not in line.lower() or "agent" not in line.lower():
        raise ValueError("entry must name both the crypto and the AI side")


def main() -> None:
    check_entry(PREDICTION)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(PREDICTION + "\n")
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written.strip() != PREDICTION:
        raise ValueError("entry.txt does not hold exactly the prediction")
    print(f"wrote {path} ({len(PREDICTION)} chars)")


if __name__ == "__main__":
    main()
