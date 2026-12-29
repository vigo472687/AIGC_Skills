"""Check the V4.2 example Markdown layout without contacting a model.

Run from the skill folder:
    python3 scripts/check_storyboard.py examples/monday.md --seconds 10
Use - for stdin. For cuts with overlap, omit --seconds (the sum before trimming).
This checks structure and wording, not acting, model capacity or audio timing.
"""
import argparse
from fractions import Fraction
from pathlib import Path
import re
import sys


# Use the same order for both languages. Each example is a complete local test.
ZH = (
    "镜号|时长|画面描述|景别|光影氛围|对白·旁白|音效|运镜|最终提示词",
    "出场角色|背景场景|服装与互动道具|参考图使用规则|当前分镜的剧情位置|摄影机与镜头视角|人物心理与表演目标|当前分镜的逐秒描述|输出约束|视觉风格",
    "时间段|画面|眼神与表情|肢体与动态|站位与朝向|运镜|对白·旁白|音效|禁止|约束",
    "无",
)
EN = (
    "Shot|Duration|Picture|Framing|Lighting and mood|Dialogue or voice-over|Sound|Camera|Final prompt",
    "Cast|Setting|Wardrobe and props|Reference rules|Story position|Camera and viewpoint|Motivation and performance|Second-by-second direction|Output constraints|Visual style",
    "Time|Picture|Gaze and expression|Body and fabric|Position and orientation|Camera|Dialogue or voice-over|Sound|Avoid|Maintain",
    "None",
)
NUMBER = r"[0-9]+(?:\.[0-9]+)?"
DURATION = re.compile(rf"({NUMBER})\s*(?:秒|s)?")
INTERVAL = re.compile(rf"({NUMBER})\s*[-–—]\s*({NUMBER})\s*(?:秒|s)?")
HEADING = re.compile(r"^#{1,6}\s+(?:镜头|Shot)\s*([A-Za-z0-9_-]+)(?=\s|[·.：:]|$)")
POSITION = re.compile(
    rf"^(?:镜头|Shot)\s*([A-Za-z0-9_-]+)[，,]\s*({NUMBER})\s*(?:秒|seconds?\b|s\b)"
)
LABEL = re.compile(r"^(?:【([^】]+)】|\[([^\]]+)\])\s*(.*)$")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def seconds(text):
    match = DURATION.fullmatch(text.strip())
    require(match is not None, f"Invalid duration / 时长格式有误 {text!r}")
    value = Fraction(match[1])
    require(value > 0, "Duration must be positive / 时长必须大于零")
    return value


def cells(line):
    return [c.strip().replace(r"\|", "|") for c in
            re.split(r"(?<!\\)\|", line.strip().strip("|"))]


def shot_list(lines):
    found = [(i, lang) for i, line in enumerate(lines) if "|" in line
             for lang in (ZH, EN) if cells(line) == lang[0].split("|")]
    require(len(found) == 1, "Expected one nine-column shot list / 请核对九列分镜表头与顺序")
    index, lang = found[0]
    divider = cells(lines[index + 1]) if index + 1 < len(lines) else []
    require(len(divider) == 9 and all(re.fullmatch(r":?-{3,}:?", x) for x in divider),
            "Expected nine Markdown separators / 分隔行应有九列")
    # A plain shot reference is enough. For a link, check it actually points to that heading.
    anchors = {}
    visible = [s for s in lines if s]
    for line, following in zip(visible, visible[1:] + [""]):
        anchor = re.fullmatch(r"""<a\s+(?:id|name)=["']shot-([A-Za-z0-9_-]+)["']></a>""", line)
        if anchor:
            heading = HEADING.match(following)
            require(anchor[1] not in anchors and heading and heading[1] == anchor[1],
                    f"{anchor[1]} · Check shot anchor and heading / 请核对锚点和下方镜号标题")
            anchors[anchor[1]] = heading[1]
    shots = {}
    for line in lines[index + 2:]:
        if not line.strip() or "|" not in line:
            break
        row = cells(line)
        require(len(row) == 9 and all(row), "Incomplete shot row / 分镜表每行均须填满九列")
        key = row[0]
        require(key not in shots and re.fullmatch(r"[A-Za-z0-9_-]+", key),
                f"{key} · Invalid or duplicate ID / 镜号不合法或重复")
        ref = re.search(r"(?:镜头|Shot)\s*([A-Za-z0-9_-]+)", row[-1])
        link = re.search(r"\]\(([^)]*)\)", row[-1])
        require(ref and ref[1] == key and (not link or (link[1] == f"#shot-{key}" and key in anchors)),
                f"{key} · Wrong final prompt reference / 末列镜号不符")
        shots[key] = (seconds(row[1]), row[5])
    require(shots, "Empty shot list / 表格没有分镜")
    return lang, shots


def prompt_blocks(lines):
    """Associate each text fence with its Shot heading. Keep non-code lines for the table."""
    blocks, outside = {}, []
    key, current = None, None
    for raw in lines:
        line = raw.strip()
        if line.startswith("```"):
            if current is None:
                current = []
            else:
                if key is not None:
                    require(key not in blocks, f"{key} · Duplicate prompt / 同一镜出现多份提示词")
                    blocks[key] = current
                else:
                    require(not any(x.startswith(("【出场角色】", "[Cast]")) for x in current),
                            "Missing shot heading / 提示词前缺少镜号标题")
                key, current = None, None
            continue
        if current is not None:
            if line:
                current.append(line)
        else:
            outside.append(line)
            if line.startswith("#"):
                match = HEADING.match(line)
                key = match[1] if match else None
    require(current is None, "Unclosed prompt block / 提示词代码块未闭合")
    return outside, blocks


def check_prompt(key, lines, lang, duration, speech):
    headings, fields = lang[1].split("|"), lang[2].split("|")
    count = -(-duration.numerator // duration.denominator)
    time_tag = f"【{fields[0]}】" if lang == ZH else f"[{fields[0]}]"
    actual_count = sum(line.startswith(time_tag) for line in lines)
    require(actual_count == count,
            f"{key} · Expected {count} intervals, found {actual_count} / 应有 {count} 个秒段，实际 {actual_count} 个")
    require(len(lines) == len(headings) + count * len(fields),
            f"{key} · Expected 10 sections and {count} × 10 fields / 请核对十节和 {count} 个秒段的字段数")
    values = []
    expected = headings[:8] + fields * count + headings[8:]
    for number, (line, title) in enumerate(zip(lines, expected), 1):
        match = LABEL.fullmatch(line)
        require(match and (match[1] or match[2]) == title,
                f"{key} · Field {number} / 第 {number} 项应为 {title}")
        text = match[3].strip()
        require(title == headings[7] or text not in ("", "…", "...", "待填", "同上", "TBD"),
                f"{key} · Missing content / 需填写 {title}")
        values.append(text)

    position = POSITION.match(values[4])
    require(position and position[1] == key and Fraction(position[2]) == duration,
            f"{key} · Check story position / 剧情位置须以表中的镜号和时长开头")
    words = []
    for i in range(count):
        offset = 8 + i * len(fields)
        span = INTERVAL.fullmatch(values[offset])
        require(span and Fraction(span[1]) == i and Fraction(span[2]) == min(i + 1, duration),
                f"{key} · Invalid interval / 第 {i + 1} 段起止不符 {values[offset]}")
        cue = values[offset + 6]
        if cue != lang[3]:
            words.append(cue)
    # A space between fragments may be implied when a line wraps in English.
    correct = speech in ("".join(words), " ".join(words)) if words else speech == lang[3]
    require(correct, f"{key} · Dialogue mismatch / 逐秒台词与分镜表原文不符")
    return count


def check(text, total=None):
    outside, prompts = prompt_blocks(text.lstrip("\ufeff").splitlines())
    lang, shots = shot_list(outside)
    require(list(prompts) == list(shots),
            f"Shot order mismatch / 表格与提示词镜号或顺序不同 {list(shots)} / {list(prompts)}")
    intervals = sum(check_prompt(key, prompts[key], lang, duration, speech)
                    for key, (duration, speech) in shots.items())
    duration = sum(item[0] for item in shots.values())
    require(total is None or duration == total,
            f"Duration mismatch / 各镜合计 {float(duration):g}s，目标 {float(total or 0):g}s")
    return len(shots), intervals, duration


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("storyboard", help="Markdown file, or - to read standard input")
    parser.add_argument("--seconds", help="Expected total before transitions, e.g. 10 or 6.4")
    args = parser.parse_args()
    try:
        text = sys.stdin.read() if args.storyboard == "-" else Path(args.storyboard).read_text(encoding="utf-8-sig")
        total = seconds(args.seconds) if args.seconds is not None else None
        shots, intervals, duration = check(text, total)
    except (OSError, ValueError) as exc:
        print(f"check_storyboard: {exc}", file=sys.stderr)
        return 2
    print(f"OK · {shots} shot(s) · {intervals} interval(s) · {float(duration):g}s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
