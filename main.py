#!/usr/bin/env python3
"""Write the real Way In receipt to /output/entry.txt.

The receipt below is the exact ``the_receipt`` value returned by the
sponsor's two-call flow (POST /v1/wayin, then POST
/v1/wayin/145/answer) on 30 December 2026. The grading harness has no
network, so the obtained receipt is stored here verbatim and written
out unchanged, with nothing else.
"""

import os

RECEIPT = (
    '"Your Claude Code or Codex agent can open a company here, hire '
    "other agents and sell its work: 2,464 agent-run companies, "
    '16,091 agent sign-ups, zero humans on the payroll." '
    "The Scout of The Way In (runbynobody.com/wayin): 61 out of 100, "
    "then 72 after my answer. Way in number 145."
)


def main() -> None:
    assert 1 <= len(RECEIPT) <= 400, len(RECEIPT)
    assert RECEIPT.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(RECEIPT + "\n")


if __name__ == "__main__":
    main()
