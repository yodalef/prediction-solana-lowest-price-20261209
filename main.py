"""Write the SOL 24-hour low prediction to /output/entry.txt."""

import os

# The call: one specific dollar low plus one short reason, kept under the limit.
# A low below today's range is the whole point of the prediction: timid calls
# that sit inside the range already traded are not predictions at all.
PREDICTION = (
    "SOL bottoms at $55.80 in the next 24 hours, because the slide "
    "that already cut 17% this week has not found a floor yet."
)

CHAR_LIMIT = 180


def main():
    line = PREDICTION.strip()
    if not line:
        raise SystemExit("entry is empty")
    if len(line) > CHAR_LIMIT:
        raise SystemExit(
            "entry is %d characters, over the %d limit" % (len(line), CHAR_LIMIT)
        )
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print("wrote %d characters to entry.txt" % len(line))


if __name__ == "__main__":
    main()
