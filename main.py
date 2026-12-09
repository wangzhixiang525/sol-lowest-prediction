import os
line = "Lowest SOL in next 24h: $57.85 - broke $59 support after -18% in 7 days, 24h low $58.63, momentum down to $57.85."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)