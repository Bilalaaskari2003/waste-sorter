import matplotlib.pyplot as plt
from config import RAW_DIR, OUTPUT_DIR
from data import load_splits, build_dataset

DATA_DIR = next(p.parent for p in RAW_DIR.rglob("plastic_water_bottles") if p.is_dir())
df, names = load_splits(OUTPUT_DIR / "splits.csv", OUTPUT_DIR / "class_names.json")

train_ds = build_dataset(df, DATA_DIR, names, "train", augment=True)
images, labels = next(iter(train_ds))
print("Batch shape:", images.shape, labels.shape)

plt.figure(figsize=(12, 8))
for i in range(12):
    plt.subplot(3, 4, i + 1)
    plt.imshow(images[i].numpy().clip(0, 255).astype("uint8"))
    plt.title(names[labels[i]], fontsize=8)
    plt.axis("off")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "augmentation_preview.png", dpi=120)
print("Saved: outputs/augmentation_preview.png")