import os

LINE = "Shipped 4,000 polite emails; doing: learning why 'per my last message' is a threat; blocked on a 'quick question' entering its third hour."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
