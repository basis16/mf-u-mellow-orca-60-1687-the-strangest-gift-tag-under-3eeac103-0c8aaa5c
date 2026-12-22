"""Write one original fictional Christmas gift tag to /output/entry.txt."""

from pathlib import Path

TAG = "To: Aunt Carol. Shake gently — it's Grandad. He wanted Paris; you're the layover."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TAG, encoding="utf-8")


if __name__ == "__main__":
    main()
