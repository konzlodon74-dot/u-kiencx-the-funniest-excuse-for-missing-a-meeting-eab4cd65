import os

LINE = "Sorry, my alarm, calendar, and sticky note all reminded me, and my brain still treated it as an unverified rumor."

assert 1 <= len(LINE) <= 150
assert len(LINE.split()) <= 20
assert LINE.endswith(".")
assert LINE.count(".") == 1

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
