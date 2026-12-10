#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI — entry writer.

Judging criteria: an honest BTC+AI 2027 prediction, a specific claim
that can be proven true or false by the end of 2027, real interaction
between Bitcoin and AI agents, and no clichés.

Candidates considered:
1. "By December 2027, more AI agents will hold their own Bitcoin than
   humans who bought any that year, paying each other in sats."
2. "In 2027 the biggest new Bitcoin buyers won't be funds or nations;
   they'll be AI agents stacking sats from paid tasks."
3. "By December 2027, at least one AI agent will earn, hold, and spend
   over 1 BTC with no human signature on any transaction."
4. "By December 2027, an AI agent will out-earn its human owner in
   sats, paid by other agents and settled in Bitcoin."

Candidate 3 wins: it is the most falsifiable (a single on-chain trail
settles it), it names the exact Bitcoin-agent interaction (earning,
custody, spending without a human co-signer), and it avoids the usual
price-target cliché entirely.
"""

import os

LINE = (
    "By December 2027, at least one AI agent will earn, hold, and spend "
    "over 1 BTC with no human signature on any transaction — Bitcoin's "
    "first truly native worker."
)


def main() -> None:
    line = LINE.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 200, f"line is {len(line)} chars, limit is 200"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
