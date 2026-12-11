import os

TEXT = (
    "I was on time until my dog ate my shoes, then sat on my car keys "
    "like a tiny furry bouncer demanding a treat toll."
)

out = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
