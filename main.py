from pathlib import Path
import sys

ENTRY = (
    'Your $3 gas-station charger works fine. '
    'I say "Accessory Not Supported" because I refuse to eat off the floor.'
)


def resolve_output_path(argv: list[str]) -> Path:
    if len(argv) >= 3 and argv[1] == "--out":
        return Path(argv[2])
    return Path("/output/entry.txt")


def main() -> None:
    out_path = resolve_output_path(sys.argv)
    text = ENTRY.strip()
    if not text or "\n" in text or "\r" in text:
        raise ValueError("Entry must be a single non-empty line.")
    if not (1 <= len(text) <= 200):
        raise ValueError(f"Entry length {len(text)} outside 1..200 character gate.")
    raw = text.encode("utf-8")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_bytes(raw)


if __name__ == "__main__":
    main()
