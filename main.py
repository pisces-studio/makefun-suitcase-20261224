import os

LINE = "You unpacked your tan, your photos, your stories. I'm still by the door, zipped around a wet swimsuit and two hotel keycards."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
