"""One Line for 2027: Bitcoin and AI.

Writes a single honest, checkable prediction about Bitcoin and AI
agents in 2027 to /output/entry.txt.
"""

import os

LINE = (
    "I expect at least one major AI-agent platform to let agents pay "
    "each other in bitcoin by end-2027, yet bitcoin still closes the "
    "year below $200,000 — call it 60/40."
)


def main() -> None:
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
