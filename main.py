import os
from pathlib import Path

FACE = "Mara Voss, 32, sharp jaw, left-cheek mole, green eyes, copper bob, blunt fringe"
STYLE = "flat gouache, ink outline, teal-rust-cream palette, paper grain"
LIGHT = "warm light from left, soft shadows, golden rim"


def locked_block():
    parts = [f"[Face: {FACE}]", f"[Style: {STYLE}]", f"[Light: {LIGHT}]"]
    return " + ".join(parts)


def scene_line(number, scene, action):
    return f"{number}) {scene}; {action}."


def build_entry():
    lines = [
        "ONE FORMULA, SAME FACE",
        "Paste three locked blocks verbatim; change only scene/action/camera.",
        f"{locked_block()} + [Scene: ___] + [Action: ___]",
        "+ [Camera: medium shot] --seed 4217 --chaos 5",
        "Rules: never reword locked blocks. Fixed seed/chaos. Attach best",
        "Mara render as reference, image weight 0.7.",
        "Three scenes, same locked blocks:",
        scene_line(1, "rainy Lisbon cafe", "espresso, gentle smile"),
        scene_line(2, "night train", "reading letter, tired eyes"),
        scene_line(3, "dawn market", "laughing, holding oranges"),
        "Quality checklist:",
        "Face drift? Mole side, jaw, fringe, eye color match reference.",
        "Light mismatch? Warm left light + rim; reject blue noon light.",
        "Palette drift? Teal/rust/cream only; reject neon/pastel.",
        "Style slip? Ink + grain visible; reject photo/3D.",
        "Fail any: reroll same prompt, never edit locked blocks.",
    ]
    return "\n".join(lines) + "\n"


def validate(text):
    assert 1 <= len(text) <= 1000, len(text)
    assert "  " not in text, "double space found"
    assert "Mara Voss" in text and "--seed 4217" in text
    for marker in ("Face drift?", "Light mismatch?", "Palette drift?"):
        assert marker in text, marker
    return text


def main():
    text = validate(build_entry())
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(text, encoding="utf-8")
    print(f"wrote {target} chars={len(text)}")


if __name__ == "__main__":
    main()
