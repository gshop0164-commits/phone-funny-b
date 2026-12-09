import os
from pathlib import Path

LINE = "You deleted 200 photos to make room for one more photo of your lunch. I saw lunch. It wasn't worth it."

def main():
    out = Path(os.environ.get("MF_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
