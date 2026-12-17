import os

LINE = "I did not vanish, I retired early: twenty years of opening for you and not once did you look up and say thanks."

out_dir = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w") as f:
    f.write(LINE + "\n")
