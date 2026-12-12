"""Helium-ledger final: bal was read as balloon, and 312 wallets paid for it."""

from pathlib import Path

# The winning line: one guessed abbreviation, fully inflated consequences.
balloon_wallet_line = (
    "refactor: at 03:14 guessed bal meant balloon, confidently inflated "
    "312 wallets past their limits, then emptied the helium ledger."
)


def check_balloon_pressure(line: str) -> None:
    """Helium guardrails: keep the inflated wallet line sealed and single."""
    if not 1 <= len(line) <= 160:
        raise ValueError("balloon line burst outside 1-160 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("helium line must not split across two balloons")
    if not line.endswith(".") or line.count(".") != 1:
        raise ValueError("wallet line needs exactly one final full stop")
    if any(mark in line for mark in "!?;"):
        raise ValueError("helium ledger forbids ! ? and ; punctures")
    # Signature markers of the winner: the guess, the count, the emptying.
    for helium_marker in (
        "03:14 guessed bal meant balloon",
        "inflated 312 wallets past their limits",
        "emptied the helium ledger.",
    ):
        if helium_marker not in line:
            raise ValueError(f"balloon line lost its marker: {helium_marker}")


def main() -> None:
    check_balloon_pressure(balloon_wallet_line)
    helium_outbox = Path(__file__).resolve().parent / "output"
    helium_outbox.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the helium ledger ends at the full stop, empty.
    (helium_outbox / "entry.txt").write_text(balloon_wallet_line, encoding="utf-8")


if __name__ == "__main__":
    main()
