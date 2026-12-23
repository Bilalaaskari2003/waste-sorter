import sys
import json
import numpy as np
import tensorflow as tf
from PIL import Image
from config import OUTPUT_DIR, BASE_DIR, MATERIAL_MAP

# Use: python eval_holdout.py model.keras      (purana model)
#      python eval_holdout.py model_v2.keras   (naya model)
model_file = sys.argv[1] if len(sys.argv) > 1 else "model.keras"
HOLDOUT = BASE_DIR / "data" / "custom" / "holdout"
TRUE_CLASS = "plastic_water_bottles"
IMG_SIZE = 224

model = tf.keras.models.load_model(OUTPUT_DIR / model_file)
with open(OUTPUT_DIR / "class_names.json") as f:
    names = json.load(f)

files = sorted(p for p in HOLDOUT.iterdir()
               if p.suffix.lower() in (".jpg", ".jpeg", ".png"))
if not files:
    raise SystemExit(f"Holdout folder khali hai: {HOLDOUT}")

true_material, true_bin = MATERIAL_MAP[TRUE_CLASS]
ok_cls = ok_mat = ok_bin = 0

print(f"Model: {model_file} | Holdout photos: {len(files)}\n")
for p in files:
    img = Image.open(p).convert("RGB").resize((IMG_SIZE, IMG_SIZE))
    arr = np.expand_dims(np.array(img, dtype="float32"), 0)
    probs = model.predict(arr, verbose=0)[0]
    pred = names[int(probs.argmax())]
    mat, b = MATERIAL_MAP[pred]
    ok_cls += pred == TRUE_CLASS
    ok_mat += mat == true_material
    ok_bin += b == true_bin
    print(f"{p.name:30s} -> {pred:28s} {probs.max():.0%}  "
          f"material={mat:8s} bin={b}")

n = len(files)
print(f"\nClass accuracy:    {ok_cls}/{n} = {ok_cls / n:.0%}")
print(f"Material accuracy: {ok_mat}/{n} = {ok_mat / n:.0%}")
print(f"Bin accuracy:      {ok_bin}/{n} = {ok_bin / n:.0%}")