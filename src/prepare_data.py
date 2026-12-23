import pandas as pd
from config import RAW_DIR, OUTPUT_DIR, MATERIAL_MAP

# Wo folder dhoondo jis ke andar class folders hain
DATA_DIR = None
for p in RAW_DIR.rglob("plastic_water_bottles"):
    if p.is_dir():
        DATA_DIR = p.parent
        break

if DATA_DIR is None:
    raise SystemExit("Dataset nahi mila. data/raw/ ma extract kiya hai?")

print("Data folder:", DATA_DIR)

rows = []
for cls_dir in sorted(DATA_DIR.iterdir()):
    if not cls_dir.is_dir():
        continue
    for img in cls_dir.rglob("*"):
        if img.suffix.lower() in (".jpg", ".jpeg", ".png"):
            rows.append({
                "path": str(img),
                "class": cls_dir.name,
                "type": ("real_world" if "real_world" in img.parts
                    else "custom" if "custom" in img.parts
                         else "default"),
            })

df = pd.DataFrame(rows)
print("Total images:", len(df))
print("Total classes:", df["class"].nunique())

# Mapping check
ds, mp = set(df["class"]), set(MATERIAL_MAP)
print("Dataset ma hain, mapping ma nahi:", ds - mp)
print("Mapping ma hain, dataset ma nahi:", mp - ds)

df["material"] = df["class"].map(lambda c: MATERIAL_MAP.get(c, ("Unknown", "Unknown"))[0])
df["bin"] = df["class"].map(lambda c: MATERIAL_MAP.get(c, ("Unknown", "Unknown"))[1])

print(df["material"].value_counts())
print(df.groupby(["class", "type"]).size().unstack())

OUTPUT_DIR.mkdir(exist_ok=True)
df.to_csv(OUTPUT_DIR / "waste_metadata.csv", index=False)
print("Saved: outputs/waste_metadata.csv")