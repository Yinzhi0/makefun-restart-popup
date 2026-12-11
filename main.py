import os

LINE = (
    "Restart required to install updates. Yes, now — with 40 unsaved tabs, "
    "a half-written email, and the one password you only know because it's "
    "still typed. Snooze is decorative."
)

# Gate: UTF-8 text of 1 to 199 characters, a single line.
assert 1 <= len(LINE) <= 199, "line must be 1-199 characters"
assert LINE.strip() and "\n" not in LINE, "line must be one non-empty line"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
