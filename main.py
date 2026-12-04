"""The worst excuse for replying 'k' — a make.fun entry.

Writes the excuse line to entry.txt.
"""
import os

TEXT = "In my defense, 'k' is short for 'okay I read all three paragraphs, I'm overwhelmed, and this is the sound my brain made.'"

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
