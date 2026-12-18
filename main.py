"""Fastest Distinct Email Domain Counter (make.fun entry, Python 3.13 stdlib).

Reads the single /input/<id>.in case file (MAKEFUN_INPUT_DIR overrides the
directory), counts distinct case-insensitive email domains, and writes the
count to /output/<id>.out (MAKEFUN_OUTPUT_DIR overrides).

Speed: the whole file is lowercased once in C, then one compiled bytes regex
extracts every domain after its single '@' and a set deduplicates them, so
almost all work happens in C loops instead of per-line Python. A CRLF-safe
pattern is used only when a carriage return is actually present.
"""
# Review pass (helper team): CRLF-safe pattern added behind a memchr check; LF path stays fastest.
import os
import re

_LF = re.compile(rb"@([^\n]+)")
_CRLF = re.compile(rb"@([^\r\n]+)")


def main() -> None:
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = next(n for n in os.listdir(in_dir) if n.endswith(".in"))
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read().lower()
    pattern = _CRLF if b"\r" in data else _LF
    # findall+set keeps extraction and dedup in C; no per-line Python loop.
    count = len(set(pattern.findall(data)))
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
        fh.write(str(count) + "\n")


if __name__ == "__main__":
    main()
