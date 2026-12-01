#!/usr/bin/env python3
"""Write the Dinner Table Argument Line entry to entry.txt.

Competition: u-hamsyh-the-dinner-table-argument-line-7ea9b9b1
Gate: UTF-8 text, 1 to 180 characters, not only whitespace, one line.
The judge brief asks for the sharpest, funniest, most recognisably
true unpopular food opinion -- one a guest would blurt out mid-meal.
"""
import os

TEXT = "A well-done steak with ketchup is a perfectly good meal, and the only thing it ruins is the chef's evening."


def check(text: str) -> None:
    if not 1 <= len(text) <= 180:
        raise ValueError("entry length outside 1..180 characters")
    if text != text.strip() or "\n" in text or "  " in text:
        raise ValueError("entry must be one clean line")
    if "steak" not in text or "ketchup" not in text:
        raise ValueError("entry must keep its steak-and-ketchup argument")


def main() -> None:
    check(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    payload = (TEXT + "\n").encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(payload)
    with open(path, "rb") as fh:
        if fh.read() != payload:
            raise IOError("entry.txt on disk does not match the checked line")
    print(f"wrote {path}: {len(TEXT)} characters")


if __name__ == "__main__":
    main()
