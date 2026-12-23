import pandas as pd
import matplotlib.pyplot as plt
from sklearn.metrics import confusion_matrix, classification_report, ConfusionMatrixDisplay
from config import OUTPUT_DIR, MATERIAL_MAP

df = pd.read_csv(OUTPUT_DIR / "test_predictions.csv")
df["true_material"] = df["class"].map(lambda c: MATERIAL_MAP[c][0])
df["pred_material"] = df["pred"].map(lambda c: MATERIAL_MAP[c][0])
df["true_bin"] = df["class"].map(lambda c: MATERIAL_MAP[c][1])
df["pred_bin"] = df["pred"].map(lambda c: MATERIAL_MAP[c][1])

print(f"Class accuracy:    {(df['class'] == df['pred']).mean():.4f}")
print(f"Material accuracy: {(df['true_material'] == df['pred_material']).mean():.4f}")
print(f"Bin accuracy:      {(df['true_bin'] == df['pred_bin']).mean():.4f}")

print("\nDefault vs real_world (class accuracy):")
print(df.groupby("type").apply(lambda g: (g["class"] == g["pred"]).mean()))

print("\nMaterial report:")
print(classification_report(df["true_material"], df["pred_material"]))

# Material confusion matrix
labels = sorted(df["true_material"].unique())
cm = confusion_matrix(df["true_material"], df["pred_material"], labels=labels)
ConfusionMatrixDisplay(cm, display_labels=labels).plot(xticks_rotation=45)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "material_confusion.png", dpi=120)

# Sab se zyada ghalat classes
wrong = df[df["class"] != df["pred"]]
print("\nTop 10 confusions:")
print(wrong.groupby(["class", "pred"]).size().sort_values(ascending=False).head(10))