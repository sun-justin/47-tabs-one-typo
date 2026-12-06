import os

LINE = "I opened 47 tabs because the typo in tab 1 looked confident, so I needed 46 independent sources to prove one letter wrong."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
