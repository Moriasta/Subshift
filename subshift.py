"""Shift UTF-8 SRT subtitles without changing the source."""
import argparse
import re
from pathlib import Path

STAMP = r"[0-9]{2,}:[0-5][0-9]:[0-5][0-9],[0-9]{3}"
TIMING = re.compile(rf"({STAMP})([ \t]*-->[ \t]*)({STAMP})(.*)")


def millis(value):
    h, m, s, ms = map(int, re.split("[:,]", value))
    return ((h * 60 + m) * 60 + s) * 1000 + ms


def stamp(value):
    seconds, ms = divmod(max(0, value), 1000)
    minutes, s = divmod(seconds, 60)
    h, m = divmod(minutes, 60)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"


def shift(text, offset):
    bom = "\ufeff" if text.startswith("\ufeff") else ""
    blocks = re.split(r"((?:\r?\n[ \t]*){2,})", text[len(bom):])
    result = []
    for i in range(0, len(blocks), 2):
        lines = blocks[i].splitlines(keepends=True)
        if not blocks[i].strip():
            continue
        pos = int(lines[0].strip().isdigit())
        if len(lines) < pos + 2:
            raise ValueError(f"Incomplete cue {i // 2 + 1}")
        line = lines[pos].rstrip("\r\n")
        match = TIMING.fullmatch(line)
        if not match:
            raise ValueError(f"Invalid timing in cue {i // 2 + 1}")
        start, arrow, end, suffix = match.groups()
        a, b = millis(start) + offset, millis(end) + offset
        if b <= a:
            raise ValueError(f"Invalid duration in cue {i // 2 + 1}")
        if b <= 0:
            continue
        lines[pos] = stamp(a) + arrow + stamp(b) + suffix + lines[pos][len(line):]
        result.extend(lines + blocks[i + 1:i + 2])
    if not result:
        raise ValueError("No captions remain after shifting")
    return bom + "".join(result)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("milliseconds", type=int)
    args = parser.parse_args()
    target = args.source.with_suffix(".shifted.srt")
    try:
        output = shift(args.source.read_bytes().decode("utf-8"), args.milliseconds)
        with target.open("xb") as stream:
            stream.write(output.encode("utf-8"))
    except (ValueError, OSError) as error:
        parser.error(str(error))
    print(target)


if __name__ == "__main__":
    main()
