import os

LINE = "Three days home and still unopened by the door: me, your wet swimsuit, two hotel keycards, and the TSA note you never read."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
