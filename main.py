import os
line = "This is your 214th 6:30 performance and my 203rd no; give me nine minutes and tomorrow-me will pretend this was discipline."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(line)
