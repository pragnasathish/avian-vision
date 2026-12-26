
import tensorflow as tf
import numpy as np
import json
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = BASE_DIR / "model" / "bird_model_v2.tflite"
CLASSES_PATH = BASE_DIR / "model" / "classes_v2.json"
IMAGE_PATH = BASE_DIR / "external_bird.jpg"

print("Loading TensorFlow Lite model...")

# Load interpreter
interpreter = tf.lite.Interpreter(
    model_path=str(MODEL_PATH)
)

interpreter.allocate_tensors()

input_details = interpreter.get_input_details()
output_details = interpreter.get_output_details()

# Load class names
with open(CLASSES_PATH, "r") as f:
    classes = json.load(f)

print("TensorFlow Lite model loaded!")

# Load image
image = tf.keras.utils.load_img(
    IMAGE_PATH,
    target_size=(224, 224)
)

image_array = tf.keras.utils.img_to_array(image)
image_array = np.expand_dims(image_array, axis=0)

# Ensure correct input type
input_dtype = input_details[0]["dtype"]
image_array = image_array.astype(input_dtype)

# Run prediction
interpreter.set_tensor(
    input_details[0]["index"],
    image_array
)

interpreter.invoke()

predictions = interpreter.get_tensor(
    output_details[0]["index"]
)[0]

# Get top 3 predictions
top_indices = np.argsort(predictions)[::-1][:3]

print("\n========== TFLITE PREDICTION ==========")
print("Image:", IMAGE_PATH.name)

for rank, index in enumerate(top_indices, start=1):
    print(
        f"{rank}. {classes[index]}: "
        f"{predictions[index] * 100:.2f}%"
    )

print("\nTensorFlow Lite prediction completed!")
