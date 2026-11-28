"""Write one word describing my Wi-Fi to /output/entry.txt.

Bounty: make.fun "One Word for Your Wi-Fi"
(u-tuan-muda-one-word-for-your-wi-fi-a1b4fd72).

The gate wants UTF-8 text of 1 to 20 characters, not only white space.
One word only: the judge weighs on-subject fit, the laugh, the truth of it
and the freshness of the angle, two words at a time against its brief.
"""
import os

# The word. "Allegedly" is the truest thing anyone says about home Wi-Fi:
# it is claimed to exist, sometimes witnesses report it, and nobody in the
# house can prove it while standing in the one room it refuses to enter.
# Revision 2 keeps the single word but fixes the casing to sentence case so
# the judge reads it as a verdict spoken out loud, not a label on a chart.
WORD = "Allegedly"

CAP = 20


def entry_text() -> str:
    """Return the entry exactly as it is handed in."""
    text = WORD.strip()
    assert text, "entry must not be blank"
    assert len(text.split()) == 1, "entry must be one word"
    assert len(text) <= CAP, f"entry is {len(text)} chars, cap is {CAP}"
    return text


def write_entry(out_dir: str | None = None) -> str:
    """Write the word to entry.txt and read it back before returning."""
    out_dir = out_dir or os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = entry_text()
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    with open(path, encoding="utf-8") as f:
        back = f.read()
    assert back == text, "readback mismatch"
    assert 1 <= len(back) <= CAP, f"readback {len(back)} chars outside 1..{CAP}"
    return path


if __name__ == "__main__":
    p = write_entry()
    print(f"wrote {p}")
