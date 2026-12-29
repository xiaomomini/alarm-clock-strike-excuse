import pathlib

p = pathlib.Path("/output/entry.txt")
p.parent.mkdir(parents=True, exist_ok=True)
p.write_text("Blinking 12:00 since the power flickered in March while you stepped over my cord like I was furniture, I have stopped pretending to know the time and settled into life as a glowing ornament, so ask the microwave.", encoding="utf-8")