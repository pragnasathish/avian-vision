
import tensorflow as tf
import numpy as np
import json
import sys

from pathlib import Path
from tensorflow.keras.utils import load_img, img_to_array

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = BASE_DIR / "model" / "bird_model.keras"
CLASS_PATH = BASE_DIR / "model" / "classes.json"

IMAGE_SIZE = (224, 224)

# Get image path from terminal
if len(sys.argv) < 2:
    print("Usage: python training/predict_bird.py image_path")
    sys.exit(1)

IMAGE_PATH = Path(sys.argv[1]).expanduser()

if not IMAGE_PATH.is_file():
    print("Image not found:", IMAGE_PATH)
    sys.exit(1)

# Load trained model
print("Loading trained bird recognition model...")

model = tf.keras.models.load_model(MODEL_PATH)

# Load species names
with open(CLASS_PATH, "r") as f:
    class_names = json.load(f)

# Load and preprocess image
image = load_img(
    IMAGE_PATH,
    target_size=IMAGE_SIZE,
    color_mode="rgb"
)

image_array = img_to_array(image)
image_array = np.expand_dims(image_array, axis=0)

# Predict
predictions = model.predict(image_array, verbose=0)[0]

# Get top 3 predictions
top_indices = np.argsort(predictions)[-3:][::-1]

print("\n========== BIRD PREDICTION ==========")

for rank, index in enumerate(top_indices, start=1):
    confidence = predictions[index] * 100

    print(
        f"{rank}. {class_names[index]}: "
        f"{confidence:.2f}%"
    )

print("\nPrediction completed!")
