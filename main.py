import os

LINE = "Sorry I vanished when it rained, but a gust on Fifth offered me early retirement and I have forty broken ribs."

out_dir = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w") as f:
    f.write(LINE + "\n")
