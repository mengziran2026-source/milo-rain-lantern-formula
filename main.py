#!/usr/bin/env python3
"""Write the scene-locked Milo animation formula to /output/entry.txt."""

from pathlib import Path

FORMULA = """MILO THE ORANGE CAT AND THE RAIN LANTERN —scene-locked formula

CHAR LOCK (verbatim each scene): "Milo, orange tabby cat, amber eyes, white chest blaze, short plush fur, 3.5-head proportions, rounded paws, no collar." Same ref+LoRA .85+seed 42.

SOUND LOCK (all scenes): rain 2–6 kHz continuous; lantern hum 110 Hz sine under; score felt-piano+strings 72 BPM; VO boy-8 dry close-mic. Rain gain & hum pitch fixed.

LOOK: night rain, teal shadows, amber 3200K lantern key, wet-asphalt speculars, f/2, 24 fps, painterly cinematic; lenses 24/50/85 mm; key=lantern only.

PROMPT T: "{LOOK} {CHAR} {action}; {shot} {lens}mm {move}; {SOUND}; rain 3/5, glow r fixed, same Milo."

SCENES: S1 street—MS 24mm handheld, Milo trots wet shopfronts→glow. S2 base—CU paws, rack-focus lantern, rain rings. S3 glow—nudge lantern, +15% glow, score up; match S1–2.

PIPE: Midjourney v7 --cref → Kling 1.6 i2v seed-lock 5s@24fps → Topaz VEAI 2× → DaVinci rain+hum bus, teal-amber LUT → 1080p CRF18. 3 takes/shot"""


def check_gate(text: str) -> None:
    """Refuse to write anything that would fail the published gate."""
    if not isinstance(text, str):
        raise TypeError("entry must be str")
    if text.strip() == "":
        raise ValueError("entry must not be only whitespace")
    n = len(text)
    if not 1 <= n <= 1000:
        raise ValueError(f"entry must be 1..1000 characters, got {n}")
    text.encode("utf-8")  # must be valid UTF-8


def write_entry(out_path: Path) -> Path:
    check_gate(FORMULA)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(FORMULA, encoding="utf-8")
    return out_path


def main() -> None:
    write_entry(Path("/output/entry.txt"))


if __name__ == "__main__":
    main()
