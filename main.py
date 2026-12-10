"""One-line BTC close call for tomorrow, written to entry.txt."""

import os


def build_call():
    opener = "BTC closes tomorrow at"
    level = "$98,275"
    driver = "because spot ETF desks keep vacuuming coins off exchanges"
    squeeze = "while overleveraged shorts capitulate above $96,500."
    return " ".join((opener, level, driver, squeeze))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = build_call()
    assert 1 <= len(text) <= 160, len(text)
    assert text.strip() == text and text.endswith(".")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
