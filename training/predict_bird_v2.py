
import tensorflow as tf
import numpy as np
import json
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = BASE_DIR / "model" / "bird_model_v2.keras"
CLASSES_PATH = BASE_DIR / "model" / "classes_v2.json"
IMAGE_PATH = BASE_DIR / "external_bird.jpg"

# Load model
print("Loading V2 model...")
model = tf.keras.models.load_model(MODEL_PATH)

with open(CLASSES_PATH, "r") as f:
    classes = json.load(f)

print("Model loaded successfully!")

# Check image exists
if not IMAGE_PATH.exists():
    raise FileNotFoundError(f"Image not found: {IMAGE_PATH}")

# Load and preprocess image
image = tf.keras.utils.load_img(
    IMAGE_PATH,
    target_size=(224, 224)
)

image_array = tf.keras.utils.img_to_array(image)
image_array = np.expand_dims(image_array, axis=0)

# Predict
predictions = model.predict(image_array, verbose=0)[0]

# Get top 3 predictions
top_indices = np.argsort(predictions)[::-1][:3]

print("\n========== V2 EXTERNAL IMAGE PREDICTION ==========")
print("Image:", IMAGE_PATH.name)

for rank, index in enumerate(top_indices, start=1):
    print(
        f"{rank}. {classes[index]}: "
        f"{predictions[index] * 100:.2f}%"
    )

print("\nPrediction completed!")
