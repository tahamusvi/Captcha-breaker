import shutil
from pathlib import Path
from PIL import Image

base_dir = Path(__file__).parent

raw_dir = base_dir / "data" / "raw"
normalized_dir = base_dir / "data" / "normalized"
invalid_dir = base_dir / "data" / "invalid"

normalized_dir.mkdir(parents=True, exist_ok=True)
invalid_dir.mkdir(parents=True, exist_ok=True)

total = 0
normalized = 0
skipped = 0
invalid = 0

for file_path in sorted(raw_dir.iterdir()):
    if not file_path.is_file():
        continue

    total += 1

    output_path = normalized_dir / f"{file_path.stem}.png"

    if output_path.exists():
        skipped += 1
        continue

    try:
        with Image.open(file_path) as img:
            img.verify()

        with Image.open(file_path) as img:
            img = img.convert("RGB")
            img.save(output_path, format="PNG")

        normalized += 1

        print(f"[NORMALIZED] {output_path.name}")

    except Exception as e:
        shutil.copy2(
            file_path,
            invalid_dir / file_path.name
        )

        invalid += 1

        print(f"[INVALID] {file_path.name}: {e}")

print("\n--- Summary ---")
print(f"Total:      {total}")
print(f"Normalized: {normalized}")
print(f"Skipped:    {skipped}")
print(f"Invalid:    {invalid}")