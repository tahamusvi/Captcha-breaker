import hashlib
import shutil
from pathlib import Path
from PIL import Image

base_dir = Path(__file__).parent

raw_dir = base_dir / "data" / "raw"
duplicates_dir = base_dir / "data" / "duplicates"

duplicates_dir.mkdir(parents=True, exist_ok=True)

seen = set()
total = 0
duplicates = 0
errors = 0

for file_path in sorted(raw_dir.iterdir()):
    if not file_path.is_file():
        continue

    total += 1

    try:
        with Image.open(file_path) as img:
            img = img.convert("RGB")

            image_hash = hashlib.sha256(
                str(img.size).encode() + img.tobytes()
            ).hexdigest()

        if image_hash in seen:
            shutil.move(
                str(file_path),
                str(duplicates_dir / file_path.name)
            )

            duplicates += 1
            print(f"[DUPLICATE] {file_path.name}")

        else:
            seen.add(image_hash)

    except Exception as e:
        errors += 1
        print(f"[ERROR] {file_path.name}: {e}")

print("\n--- Summary ---")
print(f"Total:      {total}")
print(f"Unique:     {len(seen)}")
print(f"Duplicates: {duplicates}")
print(f"Errors:     {errors}")