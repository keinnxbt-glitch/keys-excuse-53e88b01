import os

LINE = (
    "In our defense, you left us beside the milk, we watched the latch "
    "click, and figured the freeloading spare under the mat could finally "
    "earn its keep."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
