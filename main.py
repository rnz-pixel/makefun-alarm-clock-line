import os
line = "Snooze me once and I won't tell anyone you set me for 6:30 with the full confidence of a 7:45 person wearing 6:30 ambitions."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(line)
