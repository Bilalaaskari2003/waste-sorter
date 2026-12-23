import json
import pandas as pd
from pathlib import Path
from sklearn.model_selection import train_test_split
from config import RAW_DIR, OUTPUT_DIR

DATA_DIR = next(p.parent for p in RAW_DIR.rglob("plastic_water_bottles") if p.is_dir())

df = pd.read_csv(OUTPUT_DIR / "waste_metadata.csv")
df["rel_path"] = df["path"].apply(lambda p: Path(p).relative_to(DATA_DIR).as_posix())
df = df.drop(columns=["path"])
df["strat"] = df["class"] + "_" + df["type"]

train_df, temp_df = train_test_split(
    df, test_size=0.30, stratify=df["strat"], random_state=42)
val_df, test_df = train_test_split(
    temp_df, test_size=0.50, stratify=temp_df["strat"], random_state=42)

train_df = train_df.assign(split="train")
val_df = val_df.assign(split="val")
test_df = test_df.assign(split="test")

final = pd.concat([train_df, val_df, test_df]).drop(columns=["strat"])
final.to_csv(OUTPUT_DIR / "splits.csv", index=False)

class_names = sorted(df["class"].unique())
with open(OUTPUT_DIR / "class_names.json", "w") as f:
    json.dump(class_names, f, indent=2)

print(final["split"].value_counts())
print(final.groupby(["split", "type"]).size().unstack())
print("Saved: outputs/splits.csv, outputs/class_names.json")