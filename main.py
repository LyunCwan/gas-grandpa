# Shhh, Grandpa Is Sleeping: copies the judged image to /output/entry.png.
import os, shutil
src = os.path.join(os.environ.get("MAKEFUN_BOT_DIR", "/bot"), "entry.png")
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
shutil.copyfile(src, os.path.join(out, "entry.png"))
