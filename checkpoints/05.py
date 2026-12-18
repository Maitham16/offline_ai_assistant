from pathlib import Path


def sections(file):
    lines = file.read_text(encoding="utf-8").splitlines()
    parts = []
    block = []
    for number, line in enumerate(lines, start=1):
        if line.startswith("## ") and block:
            parts.append((start, end, "\n".join(block)))
            block = []
        if not line.strip() or line.startswith("# "):
            continue
        if not block:
            start = number
        block.append(line)
        end = number
    if block:
        parts.append((start, end, "\n".join(block)))
    return parts


for start, end, text in sections(Path("notes/meeting.md")):
    print(start, end, text)
