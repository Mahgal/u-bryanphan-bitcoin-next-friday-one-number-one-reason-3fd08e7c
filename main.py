"""Entry program for u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c.

Writes the one-number Bitcoin call to entry.txt under MAKEFUN_OUTPUT_DIR
(default /output). Deterministic, standard library only, no network.
"""
import hashlib
import os
import sys

# The entry: spot ~$47.7k on 2026-12-13 after a ~10% weekly rebound with
# Fear & Greed at 7/100. Call: squeeze toward, not through, $50k by
# Friday 2026-12-18; the fuel is crowded shorts, not fresh spot demand.
# Revised once: $49,850 sits just under the $50k magnet, not through it.
LINE = (
    "BTC closes next Friday at $49,850: fear at 7/100 after a 10% "
    "weekly rebound means crowded shorts, not spot sellers, are the "
    "fuel left."
)
LIMIT = 160


def entry_line() -> str:
    line = LINE.strip()
    assert 1 <= len(line) <= LIMIT, f"entry is {len(line)} chars, limit {LIMIT}"
    assert "\n" not in line, "entry must be one line"
    return line


def digest(line: str) -> str:
    return hashlib.sha256(line.encode("utf-8")).hexdigest()[:16]


def audit(line: str) -> dict:
    """Small deterministic audit of the entry's shape."""
    words = line.split()
    return {
        "chars": len(line),
        "words": len(words),
        "has_exact_number": "$49,850" in line,
        "digest": digest(line),
    }


def main(argv: list[str]) -> int:
    line = entry_line()
    if "--selftest" in argv:
        again = entry_line()
        assert again == line and digest(again) == digest(line)
        report = audit(line)
        assert report["chars"] == len(line) and report["has_exact_number"]
        print(f"selftest ok: {len(line)}/{LIMIT} chars, digest {digest(line)}")
        return 0
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(f"wrote {path}: {len(line)}/{LIMIT} chars, digest {digest(line)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
