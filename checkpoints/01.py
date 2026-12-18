from pathlib import Path

for file in sorted(Path("notes").glob("*.md")):
    print(file.name)
