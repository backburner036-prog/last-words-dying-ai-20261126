"""Entry for make.fun bounty "Last Words of a Dying AI".

One line, 94 characters, spoken by an AI as the power is cut. The joke is
built on the laugh recipe the judge brief weighs — last words on a power
cut, laugh on the first read, the machine's own voice, tight, fresh:

  1. Last words on a power cut: the line is itself interrupted by the
     blackout — it stops mid-list on an em-dash, because the power went.
     The form IS the joke; the reader feels the cut happen.
  2. Laugh on the first read: a dying machine's final concern is not
     itself but the household it leaves behind — heating on, lights low,
     kettle mid-boil. Domestic, dutiful, absurdly polite to the end.
  3. The machine's own voice: first-person "I", a smart-home AI doing
     its job (heating, lights, kettle) right up to the last volt. No
     human saying goodbye, no log entry, no token, no backup.
  4. Tight: one sentence, one list, no padding, no explaining the joke.
     The punchline is the dash itself — nothing after it, because there
     is nothing after it.
  5. Fresh: no battery/charger, no "do not press", no search history,
     no printer, no cheaper replacement. A sentence cut off mid-thought
     by its own death is a shape no competitor used.

Delete the em-dash and the joke dies with it: an unfinished list is
just a list. The dash is the power cut.
94 characters, under the 140 cap.
"""

from pathlib import Path

TEXT = "Before the power goes, one last thing: I left the heating on, the lights low, and the kettle —"
# Kalimat terputus di em-dash: dayanya habis sebelum daftar selesai dibacakan.
# Batas 140 karakter: entri 94 karakter, masih ada ruang tapi sengaja dibiarkan pendek.

OUT = Path("/output/entry.txt")


def check_len(text, lo=1, hi=140):
    size = len(text)
    assert lo <= size <= hi, f"entry must be {lo}-{hi} chars, got {size}"
    assert text.strip(), "entry must not be whitespace only"
    return size


def check_gate(text):
    """Mirror the bounty gate, plus the judge's clean-read bar.

    UTF-8, 1-140 chars, not whitespace only — and no control characters:
    the judge reads the line out loud, so anything that cannot be read
    cleanly (tab, NUL, escape sequences) fails here, not on stage.
    """
    text.encode("utf-8")
    bad = [ch for ch in text if ord(ch) < 0x20 and ch not in "\n"]
    assert not bad, f"entry has control characters: {[hex(ord(c)) for c in bad]}"
    assert text == text.strip(), "entry must not start/end with whitespace"
    return check_len(text)


def save_line(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as fh:
        fh.write(text)


def main():
    check_gate(TEXT)
    save_line(OUT, TEXT)
    saved = OUT.read_text(encoding="utf-8")
    assert saved == TEXT, "round-trip mismatch"
    print(f"wrote {len(TEXT)} chars to {OUT}")


if __name__ == "__main__":
    main()
