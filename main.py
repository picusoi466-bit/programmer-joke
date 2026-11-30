# The One-Liner Room: Funniest Programmer Joke (u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802)
# Writes the one-line entry to /output/entry.txt (MAKEFUN_OUTPUT_DIR when set).
# Gate: 1 to 140 UTF-8 characters, not only whitespace.
import os

TEXT = "I named a variable 'temp' in 2019. It is still there. It has seen things. It owns the codebase now."

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
