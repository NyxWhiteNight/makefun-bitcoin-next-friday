"""One Bitcoin price call for next Friday, with a single reason."""
import os

ENTRY = '$49,600 by Friday: Fear & Greed at 7 and $10B+ in Q4 long liquidations have flushed leverage, leaving crowded shorts vulnerable to one ETF inflow day.'


def validate_entry(text: str) -> str:
    """Gate rules: a single non-blank line of 1 to 160 characters."""
    assert text.strip(), "entry must not be blank"
    assert "\n" not in text.strip(), "entry must be a single line"
    assert 1 <= len(text) <= 160, f"entry is {len(text)} characters, limit is 160"
    return text


def main() -> None:
    validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
