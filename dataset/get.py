import hashlib
import time
from pathlib import Path
from PIL import Image
from io import BytesIO
import requests


URL = "https://golestan.iust.ac.ir/Forms/AuthenticateUser/captcha.aspx?0.7347996091038778"
COUNT = 1000
DELAY = 5

output_dir = Path(__file__).parent / "data" / "raw"
output_dir.mkdir(parents=True, exist_ok=True)

extensions = {
    "image/jpeg": ".jpg",
    "image/png": ".png",
    "image/gif": ".gif",
    "image/webp": ".webp",
}

saved = 0
duplicates = 0

for i in range(COUNT):
    try:
        response = requests.get(URL, timeout=15)
        response.raise_for_status()

        content_type = response.headers.get(
            "Content-Type", ""
        ).split(";")[0]

        if content_type not in extensions:
            print("Invalid image type")
            break

        with Image.open(BytesIO(response.content)) as img:
            img = img.convert("RGB")

            image_hash = hashlib.sha256(
                img.tobytes()
            ).hexdigest()

        file_path = output_dir / (
            image_hash + extensions[content_type]
        )

        if file_path.exists():
            duplicates += 1
            print(f"[{i + 1}/{COUNT}] Duplicate")
        else:
            file_path.write_bytes(response.content)
            saved += 1
            print(f"[{i + 1}/{COUNT}] Saved: {file_path.name}")

    except requests.RequestException as e:
        print(f"Request failed: {e}")
        break

    time.sleep(DELAY)

print("\n--- Summary ---")
print(f"Saved: {saved}")
print(f"Duplicates: {duplicates}")