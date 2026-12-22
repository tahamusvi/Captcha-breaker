from pathlib import Path
from PIL import Image, ImageOps

base_dir = Path(__file__).parent

input_dir = base_dir / "data" / "normalized"
output_dir = base_dir / "data" / "processed" / "grayscale"

output_dir.mkdir(parents=True, exist_ok=True)

processed = 0
skipped = 0
errors = 0

for file_path in sorted(input_dir.glob("*.png")):

    output_path = output_dir / file_path.name

    if output_path.exists():
        skipped += 1
        continue

    try:
        with Image.open(file_path) as img:
            gray = ImageOps.grayscale(img)
            gray.save(output_path)

        processed += 1

        print(f"[PROCESSED] {file_path.name}")

    except Exception as e:
        errors += 1
        print(f"[ERROR] {file_path.name}: {e}")

print("\n--- Summary ---")
print(f"Processed: {processed}")
print(f"Skipped:   {skipped}")
print(f"Errors:    {errors}")