import os
from pathlib import Path

LINE = "You deleted 200 photos to make room for one more photo of your lunch. I saw lunch. It wasn't worth it."

def main():
    line = LINE.strip()
    if not 1 <= len(line) <= 200:
        raise ValueError("entry line must be 1-200 characters")
    out = Path(os.environ.get("MF_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(line, encoding="utf-8")

if __name__ == "__main__":
    main()
