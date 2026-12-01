import os

ENTRY = "Go abolished exceptions, then made you write if err != nil after every line and call the copy-paste engineering."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)

print(ENTRY)
