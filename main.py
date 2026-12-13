"""One Bitcoin price call for next Friday, with one reason."""

import os

ENTRY = "$49,600 by Friday: Fear & Greed at 7 and $10B+ in Q4 long liquidations have flushed leverage, leaving crowded shorts vulnerable to one ETF inflow day."


def validate_entry(text):
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 160:
        raise ValueError("entry must be between 1 and 160 characters")
    return text


def main():
    validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
