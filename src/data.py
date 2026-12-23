import json
import pandas as pd
import tensorflow as tf

IMG_SIZE = 224
BATCH = 32

def load_splits(csv_path, names_path):
    df = pd.read_csv(csv_path)
    with open(names_path) as f:
        class_names = json.load(f)
    return df, class_names

def make_augmenter():
    return tf.keras.Sequential([
        tf.keras.layers.RandomFlip("horizontal"),
        tf.keras.layers.RandomRotation(0.08),
        tf.keras.layers.RandomZoom(0.15),
        tf.keras.layers.RandomContrast(0.2),
        tf.keras.layers.RandomBrightness(0.2, value_range=(0, 255)),
    ], name="augmentation")

def build_dataset(df, data_dir, class_names, split, augment=False):
    sub = df[df["split"] == split]
    paths = [str(data_dir / p) for p in sub["rel_path"]]
    cls_to_idx = {c: i for i, c in enumerate(class_names)}
    labels = [cls_to_idx[c] for c in sub["class"]]

    ds = tf.data.Dataset.from_tensor_slices((paths, labels))
    if split == "train":
        ds = ds.shuffle(len(paths), seed=42)

    def load(path, label):
        img = tf.io.read_file(path)
        img = tf.image.decode_image(img, channels=3, expand_animations=False)
        img = tf.image.resize(img, (IMG_SIZE, IMG_SIZE))
        return img, label

    ds = ds.map(load, num_parallel_calls=tf.data.AUTOTUNE).batch(BATCH)

    if augment:
        aug = make_augmenter()
        ds = ds.map(lambda x, y: (aug(x, training=True), y),
                    num_parallel_calls=tf.data.AUTOTUNE)
    return ds.prefetch(tf.data.AUTOTUNE)