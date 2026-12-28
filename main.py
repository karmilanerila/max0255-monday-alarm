#!/usr/bin/env python3
import os
os.makedirs("/output", exist_ok=True)
line = "I didn't oversleep \u2014 my 6:58 alarm rang, judged Monday unsafe, and put me back to sleep for my own protection."
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
print(line)
