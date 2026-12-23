import json
from collections import defaultdict

import numpy as np
import streamlit as st
import tensorflow as tf
from PIL import Image, ImageOps

from config import OUTPUT_DIR, MATERIAL_MAP

MODEL_FILE = "model_v2.keras"
CONF_THRESHOLD = 0.50
IMG_SIZE = 224

# bin type -> (bada label, bin ka naam, rang, icon)
BIN_INFO = {
    "Recyclable":     ("RECYCLABLE",       "Blue bin (recycling)",       "#1E88E5", "♻️"),
    "Non-recyclable": ("NOT RECYCLABLE",   "Black bin (general waste)",  "#37474F", "🗑️"),
    "Compost":        ("ORGANIC / COMPOST", "Green bin (organic waste)", "#2E7D32", "🌱"),
    "Donate/Reuse":   ("DONATE / REUSE",   "Donate or reuse",            "#F9A825", "👕"),
}


def bin_card(bin_type):
    title, bin_name, color, icon = BIN_INFO[bin_type]
    html = (
        f'<div style="background:{color};color:white;padding:20px;'
        f'border-radius:14px;text-align:center;margin:8px 0;">'
        f'<div style="font-size:42px;">{icon}</div>'
        f'<div style="font-size:24px;font-weight:700;">{title}</div>'
        f'<div style="font-size:17px;">Put in: {bin_name}</div>'
        f'</div>'
    )
    st.markdown(html, unsafe_allow_html=True)


def bin_legend():
    st.sidebar.header("Bin guide")
    for title, bin_name, color, icon in BIN_INFO.values():
        st.sidebar.markdown(
            f'<div style="background:{color};color:white;padding:10px;'
            f'border-radius:10px;margin-bottom:8px;">'
            f'<b>{icon} {title}</b><br>{bin_name}</div>',
            unsafe_allow_html=True,
        )


@st.cache_resource
def load_model():
    model = tf.keras.models.load_model(OUTPUT_DIR / MODEL_FILE)
    with open(OUTPUT_DIR / "class_names.json") as f:
        names = json.load(f)
    return model, names


def predict(model, names, image):
    img = image.convert("RGB").resize((IMG_SIZE, IMG_SIZE))
    arr = np.expand_dims(np.array(img, dtype="float32"), 0)
    probs = model.predict(arr, verbose=0)[0]
    top = probs.argsort()[::-1][:3]
    return [(names[i], float(probs[i])) for i in top], probs


def material_scores(names, probs):
    scores = defaultdict(float)
    for name, p in zip(names, probs):
        scores[MATERIAL_MAP[name][0]] += float(p)
    return sorted(scores.items(), key=lambda x: -x[1])


st.set_page_config(page_title="Waste Sorter", page_icon="♻️")
st.title("♻️ Waste Segregation & Recyclable Material Sorter")
st.write("Kachray ki photo upload karein ya camera se lein.")
bin_legend()

model, names = load_model()

source = st.radio("Image source", ["Upload", "Camera"], horizontal=True)
if source == "Upload":
    file = st.file_uploader("Image", type=["jpg", "jpeg", "png"])
else:
    file = st.camera_input("Photo lein")

if file:
    image = ImageOps.exif_transpose(Image.open(file))
    st.image(image, width="stretch")

    results, probs = predict(model, names, image)
    best_cls, best_conf = results[0]
    mat_scores = material_scores(names, probs)
    best_mat, mat_conf = mat_scores[0]

    if mat_conf < CONF_THRESHOLD:
        # Material hi pakka nahi
        st.warning(f"Not sure (confidence {mat_conf:.0%}). "
                   "Please try a clearer photo with a plain background.")
    elif best_conf < CONF_THRESHOLD:
        # Material pakka hai, lekin item pakka nahi, is liye bin nahi batate
        st.subheader(f"Material: {best_mat} ({mat_conf:.0%})")
        st.warning(f"Item pakka nahi ({best_cls.replace('_', ' ')}: {best_conf:.0%}). "
                   "Bin ke liye item khud check karein ya clearer photo lein.")
    else:
        _, bin_type = MATERIAL_MAP[best_cls]
        st.subheader(best_cls.replace("_", " ").title())
        st.write(f"**Material:** {best_mat} ({mat_conf:.0%})  |  "
                 f"**Item confidence:** {best_conf:.0%}")
        bin_card(bin_type)
        if best_mat == "Plastic":
            st.caption("Note: plastic ka bin item par depend karta hai "
                       "(bottles/containers recyclable, bags/straws nahi).")

    with st.expander("Top 3 items"):
        for cls, p in results:
            st.write(f"{cls.replace('_', ' ')}: {p:.1%}")

    with st.expander("Material scores"):
        for m, s in mat_scores:
            st.write(f"{m}: {s:.1%}")