import os

# Entry for make.fun: Late Again: The One-Line Excuse-Off.
# Writes exactly one line — the entry — to /output/entry.txt.
# Green light, philosophical car ahead: behind both ever since.
LINE = "Sorry I'm late — the traffic light turned green, the car in front turned philosophical, and I have been behind both ever since."
# 127 characters — inside the 140-character gate.
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
