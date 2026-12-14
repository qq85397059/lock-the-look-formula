#!/usr/bin/env python3
"""Lock the Character, Lock the Look: one reusable AI video formula.

Writes the formula (<=1000 chars) to /output/entry.txt and prints it.
Reuse for a new shot:
  python3 main.py --scene "rainy market" --action "chasing a paper boat"
prints one filled shot prompt with the identity lock verbatim.
"""
import argparse
import os

LOCK = ("Pippa Fern, 9, warm-brown skin, round face, 2 copper Afro puffs, "
        "amber eyes, gap tooth, freckles; teal dungarees, mustard tee, "
        "red sneakers, brass-key necklace; 3.5 heads tall. Soft 2D "
        "storybook, ink outline, flat cel shade; teal/mustard/copper only")
NEGATIVE = "extra fingers, hair/outfit change, text, watermark, 3D/photo"

FORMULA = """PIPPA FERN: locks verbatim, {slots} change.
1 REF: front/3-4/profile, 6 expressions, 4 poses, hands, palette; approve.
LOCK: 9, brown skin, round face, 2 copper Afro puffs, amber eyes, gap tooth, freckles, teal dungarees/mustard tee/red sneakers, brass key, 3.5 heads; 2D storybook, ink outline, cel shade, teal/mustard/copper.
2 SHOT: [LOCK] {scene}; {action}; {expression}; cam {lens/move}; {light}; {props}; neg: extra fingers, hair/outfit change, text, 3D/photo.
3 KEEP: same seed+ref/LoRA .8; wardrobe/props/bg fixed; start on last frame; match eyeline/direction/light; 6f dissolve at cuts.
4 SOUND: 1 voice (bright child alto, slight lisp), same actor/TTS; dialogue first, 140wpm, phoneme lip-sync, shut in pauses; ambience low, music -18dB under voice, SFX on action.
5 QC: reject drift/flicker/warped hands; 1 fix, re-roll last. Upscale 2x, interpolate 24fps, denoise, grade to palette; 1080x1920 H.264, -14 LUFS.
FIX: drift=ref up; flicker=motion down; lip lag=audio +-2f; colour=re-grade."""

SLOTS = ("scene", "action", "expression", "camera", "light", "props")
DEFAULTS = dict(scene="rainy market at dawn",
                action="chasing a paper boat",
                expression="determined grin",
                camera="35mm, slow push-in",
                light="soft overcast, warm shop glow left",
                props="brass key swinging, paper boat")


def fill(slots):
    return (f"{LOCK}. {slots['scene']}; {slots['action']}; "
            f"{slots['expression']}; camera {slots['camera']}; "
            f"{slots['light']}; {slots['props']}. "
            f"Same seed + character ref/LoRA 0.8. Negative: {NEGATIVE}.")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for slot in SLOTS:
        p.add_argument(f"--{slot}", default=None)
    args = p.parse_args()
    given = {s: getattr(args, s) for s in SLOTS if getattr(args, s)}
    if given:
        print(fill({**DEFAULTS, **given}))
        return
    assert 1 <= len(FORMULA) <= 1000, len(FORMULA)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(FORMULA)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(FORMULA)
    print(FORMULA)


if __name__ == "__main__":
    main()
