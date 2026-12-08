"""Emit one contrarian forecast about AI agents and crypto in 2027."""

from pathlib import Path

TARGET = Path("/output/entry.txt")
CEILING = 200

CLAUSES = (
    "In 2027, AI agents will not make crypto their money:",
    "under 5% of agent payments will settle on public chains,",
    "because irreversible bearer transfers lose to insured escrow APIs",
    "that can undo a trade.",
)


def forecast_text() -> str:
    return " ".join(CLAUSES)


def run() -> None:
    text = forecast_text()
    assert 1 <= len(text) <= CEILING, len(text)
    # The call must visibly bind the year, the agents, and crypto together.
    for keyword in ("2027", "AI agents", "crypto"):
        assert keyword in text, keyword
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    run()
