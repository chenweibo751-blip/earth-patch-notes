#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes entry writer.

Writes exactly one patch-note sentence to entry.txt in the output
directory. The sentence is a fixed, hand-written line: no input data,
no network, no randomness, so every run produces byte-identical output.
"""

import os

SENTENCE = (
    "Known issue: socks continue to despawn in pairs of one; "
    "fix scheduled for the next laundry cycle."
)


def main():
    # Directories come from the harness environment, with the
    # documented fallbacks when the variables are unset.
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    _ = input_dir  # This task ships no input data; the line is fixed.

    # Readable-by-everyone outputs: the grader reads them as another
    # user, so set a permissive umask and explicit modes.
    os.umask(0o022)
    os.makedirs(output_dir, exist_ok=True)
    try:
        os.chmod(output_dir, 0o755)
    except OSError:
        pass

    path = os.path.join(output_dir, "entry.txt")
    data = SENTENCE.encode("utf-8")
    # Self-check against the competition gate before writing: one
    # sentence, 1-180 chars (kept to 120 by the brief), a single line
    # with no trailing whitespace.
    text = SENTENCE
    if not (1 <= len(text) <= 120):
        raise ValueError("entry must be 1-120 chars, got %d" % len(text))
    if "\n" in text or text != text.strip():
        raise ValueError("entry must be a single line with no edge whitespace")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
