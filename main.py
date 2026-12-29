import pathlib

p = pathlib.Path("/output/entry.txt")
p.parent.mkdir(parents=True, exist_ok=True)
p.write_text("PLACEHOLDER", encoding="utf-8")
