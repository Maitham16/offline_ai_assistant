from pathlib import Path

for file in sorted(Path("notes").glob("*.md")):
    text = file.read_text(encoding="utf-8")
    if "Address already in use" in text:
        print(file.name)
