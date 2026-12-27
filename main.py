from pathlib import Path
import shutil

src = Path(__file__).with_name("entry.jpg")
dst = Path("/output/entry.jpg")
dst.parent.mkdir(parents=True, exist_ok=True)
shutil.copyfile(src, dst)
dst.chmod(0o644)
