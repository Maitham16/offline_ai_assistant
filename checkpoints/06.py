import re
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


def words(text):
    tokens = re.findall(r"[a-z0-9]+", text.lower())
    return {word for word in tokens if len(word) >= 4}


question = "How did we fix the preview port conflict?"
for file in sorted(Path("notes").glob("*.md")):
    for start, end, text in sections(file):
        shared = words(question) & words(text)
        if shared:
            label = file.name.ljust(14)
            print(label, len(shared), *sorted(shared))
