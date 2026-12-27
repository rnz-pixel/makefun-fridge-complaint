from pathlib import Path

LINE = "3:12 a.m., your 14th visit: you stared, took nothing, told the cat I was empty, then ate the emergency cheese; tonight your leftovers get defrosted as evidence."

target = Path("/output/entry.txt")
target.parent.mkdir(parents=True, exist_ok=True)
target.write_text(LINE, encoding="utf-8")
