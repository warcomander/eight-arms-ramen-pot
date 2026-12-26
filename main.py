#!/usr/bin/env python3
"""Eight Arms, One Ramen Pot.

Writes the entry picture to /output/entry.png. The picture is a
painterly 1024x1024 illustration of a coral octopus chef in a red
headband running a busy ramen kitchen: seven arms work at once
(straining noodles, ladling broth, placing an egg, scattering spring
onions, wiping a bowl, ringing the service bell) while the eighth
arm steals a taste of noodles straight to its grinning mouth.
The image bytes ship beside this program as entry.jpg and are copied
out unchanged, so every run produces exactly the same file.
"""

import os

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.jpg")
TARGET = "/output/entry.png"
CHUNK = 65536


def copy_bytes(source, target):
    """Copy source to target byte for byte, creating its directory."""
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(source, "rb") as src, open(target, "wb") as dst:
        while True:
            block = src.read(CHUNK)
            if not block:
                break
            dst.write(block)


def main():
    # Deterministic by construction: the shipped JPEG bytes are the
    # entry, copied unchanged on every run (no re-encoding, no clock,
    # no randomness, no network).
    copy_bytes(SOURCE, TARGET)


if __name__ == "__main__":
    main()
