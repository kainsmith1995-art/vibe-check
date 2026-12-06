from pathlib import Path

LINE = "Our codebase has the vibe of a migrations folder where 002_fix.sql apologizes for 001_fix.sql and 003_fix_for_real.sql means it."

def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
