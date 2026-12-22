from pathlib import Path
from collections import Counter
from PIL import Image

raw_dir = Path(__file__).parent / "data" / "raw"

sizes = Counter()
formats = Counter()
modes = Counter()
frames = Counter()

total_bytes = 0
count = 0

for path in raw_dir.iterdir():
    if not path.is_file():
        continue

    with Image.open(path) as img:
        sizes[img.size] += 1
        formats[img.format] += 1
        modes[img.mode] += 1
        frames[getattr(img, "n_frames", 1)] += 1

    total_bytes += path.stat().st_size
    count += 1

print(f"Total images: {count}")
print(f"Image sizes: {dict(sizes)}")
print(f"Formats: {dict(formats)}")
print(f"Color modes: {dict(modes)}")
print(f"Frame counts: {dict(frames)}")

if count:
    print(f"Average size: {total_bytes / count / 1024:.2f} KB")