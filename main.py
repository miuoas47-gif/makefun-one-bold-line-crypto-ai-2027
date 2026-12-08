#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

The entrypoint prints exactly one line to stdout: a bold, specific
prediction for crypto and AI in 2027. The line is judged alone, so the
work is in the idea and the wording, not in volume.

The program is fully deterministic: no arguments, no input files, no
randomness, no network, no clock. Every run prints the same line.
"""

PREDICTION = (
    "By the end of 2027, autonomous AI agents will execute the majority "
    "of on-chain transactions, paying each other for compute, data, and "
    "services, and the largest single holder of a top-10 cryptocurrency "
    "will be an AI agent, not a person, a fund, or an exchange."
)


def main() -> int:
    print(PREDICTION)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
