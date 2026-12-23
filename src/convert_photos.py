import sys
from pathlib import Path
from PIL import Image, ImageOps

# Use: python convert_photos.py <source_folder> <output_folder>
if len(sys.argv) != 3:
    raise SystemExit("Use: python convert_photos.py <source_folder> <output_folder>")

SRC, DST = Path(sys.argv[1]), Path(sys.argv[2])
MAX_SIDE = 512
DST.mkdir(parents=True, exist_ok=True)

count, skipped = 0, []
for p in sorted(SRC.iterdir()):
    if not p.is_file():
        continue
    try:
        img = ImageOps.exif_transpose(Image.open(p)).convert("RGB")
    except Exception:
        skipped.append(p.name)
        continue
    img.thumbnail((MAX_SIDE, MAX_SIDE))
    img.save(DST / f"crushed_{count:03d}.jpg", quality=90)
    count += 1

print(f"Converted: {count} -> {DST}")
if skipped:
    print("Parh nahi sake (in ko JPG/PNG ma convert karein):", skipped)
