import pathlib

p = pathlib.Path("/output/entry.txt")
p.parent.mkdir(parents=True, exist_ok=True)
p.write_text("You stepped over my cord like I'm furniture, so today I'm blinking 12:00 on purpose — ask the microwave, he's already set 3 minutes aside to gloat.", encoding="utf-8")