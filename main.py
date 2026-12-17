import os

ENTRY = """BENCHMARK COLD EMAIL (any product)
Subjects (pick 1): [company]'s [metric]? / [X] vs [benchmark] / [Name], one number / worth a look?

[Name] - public numbers: [company] at [X] [metric], peers near [benchmark] - a ~[$Y]/yr gap in [pain]. No public data? Swap in [trigger: hire, launch] + same math.
Proof: [peer] closed half that gap in [days] days with [one change] - no [step everyone hates].

CTA: Want the 3-line math for [company]? Reply MATH and I paste it here - no call, no deck. Numbers wrong? Reply OFF and I stop.

Follow-up day 3 (new info): [Name], the usual hidden cause is [cause] - ~[Z]% of that gap. Want the 3-line fix? Reply MATH, or OFF and I close this.

Filled: "Acme: 41% churn vs 27% peers = ~$380k/yr. RivalCo halved it in 60 days, no replatform."
Rules: real numbers only; one pain, one proof, one ask. Pilot 20, keep subject with most MATH replies, scale. Swap blanks per product; formula never changes."""


def main():
    # Write the formula exactly as judged; keep it within the 1000-char cap.
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
