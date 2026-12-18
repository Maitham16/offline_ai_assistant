from pathlib import Path

file = Path("notes") / "demo-log.md"
text = file.read_text(encoding="utf-8")
print(text)
