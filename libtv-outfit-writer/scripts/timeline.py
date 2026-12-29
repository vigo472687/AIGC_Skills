"""Convert per-look frame counts and local cues to an edit list and UTF-8 SRT.

Usage: python3 scripts/timeline.py examples/before-we-meet.json --out review
Input is on one constant frame rate timeline. End frames are exclusive.
No network, media processing or third-party dependencies.
"""
import argparse
from fractions import Fraction
import json
from pathlib import Path
import sys


def label(value, where):
    if not isinstance(value, str) or not value.strip() or not value.isprintable():
        raise ValueError(f"{where} must be a nonempty single line")
    return value.strip()


def frame_time(frame, fps):
    # Round each absolute boundary once. Adjacent cues share the same boundary.
    ms = round(1000 * frame / fps)
    minutes, rest = divmod(ms, 60_000)
    hours, minutes = divmod(minutes, 60)
    seconds, milli = divmod(rest, 1000)
    return f"{hours:02}:{minutes:02}:{seconds:02},{milli:03}"


def escape_cell(text):
    return text.replace("\\", "\\\\").replace("|", "\\|").replace("<", "&lt;").replace(">", "&gt;")


def build(data):
    if not isinstance(data, dict):
        raise ValueError("expected an object with fps and looks")
    rate = data.get("fps")
    if type(rate) not in (int, str):
        raise ValueError('fps must be an integer or a string such as "30000/1001"')
    try:
        fps = Fraction(rate)
    except (ValueError, ZeroDivisionError) as exc:
        raise ValueError("invalid fps") from exc
    if not 0 < fps <= 1000:
        raise ValueError("fps must be in (0, 1000] for millisecond SRT")
    looks = data.get("looks")
    if not isinstance(looks, list) or not looks:
        raise ValueError("looks must be a nonempty list")

    table = [f"# 剪辑表 / Edit list · {fps} fps", "",
             "尾帧不计入本段 / End frames are exclusive.", "",
             "| Look | 名称 / Name | In (f) | Out (f) | Frames | In | Out | Cues |",
             "| --- | --- | ---: | ---: | ---: | --- | --- | ---: |"]
    cursor = 0
    subtitles = []
    seen = set()
    for i, look in enumerate(looks):
        prefix = f"looks[{i}]"
        if not isinstance(look, dict):
            raise ValueError(f"{prefix} must be an object")
        key = label(look.get("id"), f"{prefix}.id")
        if key in seen:
            raise ValueError(f"duplicate look id {key}")
        seen.add(key)
        name = label(look.get("name", key), f"{prefix}.name")
        count = look.get("frames")
        if type(count) is not int or count < 1:
            raise ValueError(f"{key}: frames must be a positive integer")
        cues = look.get("cues", [])
        if not isinstance(cues, list):
            raise ValueError(f"{key}: cues must be a list")
        last = 0
        for j, cue in enumerate(cues):
            where = f"{key}.cues[{j}]"
            if not isinstance(cue, list) or len(cue) != 3:
                raise ValueError(f"{where}: expected [in_frame, out_frame, text]")
            start, end, text = cue
            if type(start) is not int or type(end) is not int or not 0 <= start < end <= count:
                raise ValueError(f"{where}: require integer frames 0 <= in < out <= {count}")
            if start < last:
                raise ValueError(f"{where}: overlapping or out-of-order cues")
            if not isinstance(text, str) or not text.strip():
                raise ValueError(f"{where}: missing caption text")
            lines = text.splitlines()
            text = "\n".join(label(line, where) for line in lines)
            t0, t1 = (frame_time(cursor + f, fps) for f in (start, end))
            subtitles.append(f"{len(subtitles) + 1}\n{t0} --> {t1}\n{text}\n\n")
            last = end
        limit = cursor + count
        table.append(f"| {escape_cell(key)} | {escape_cell(name)} | {cursor} | {limit} | "
                     f"{count} | {frame_time(cursor, fps)} | {frame_time(limit, fps)} | {len(cues)} |")
        cursor = limit
    table.extend(["", f"合计 / Total · {cursor} frames · {frame_time(cursor, fps)} · "
                  f"{len(subtitles)} cues", ""])
    return "\n".join(table), "".join(subtitles)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="JSON with fps, looks and local cues")
    parser.add_argument("--out", type=Path, help="new directory, omit for preview")
    args = parser.parse_args()
    try:
        table, srt = build(json.loads(args.input.read_text(encoding="utf-8-sig")))
        if args.out is not None:
            args.out.mkdir(parents=True, exist_ok=False)
            for filename, content in (("cuts.md", table), ("captions.srt", srt)):
                with (args.out / filename).open("x", encoding="utf-8", newline="\n") as stream:
                    stream.write(content)
            print(f"Saved cuts.md and captions.srt in {args.out}")
        print(table, end="")
    except (OSError, ValueError) as exc:
        print(f"timeline: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
