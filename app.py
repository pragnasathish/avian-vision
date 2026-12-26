
from io import BytesIO
from pathlib import Path
import json
import numpy as np
import threading

from flask import Flask, request, jsonify, render_template
from flask_cors import CORS

import tensorflow as tf
from tensorflow.keras.utils import load_img, img_to_array


# Initialize Flask application
app = Flask(__name__)
CORS(app)

# Project paths
BASE_DIR = Path(__file__).resolve().parent

MODEL_PATH = BASE_DIR / "model" / "bird_model_v2.tflite"
CLASSES_PATH = BASE_DIR / "model" / "classes_v2.json"

# Load TensorFlow Lite model
print("Loading TensorFlow Lite Bird Recognition Model...")

interpreter = tf.lite.Interpreter(
    model_path=str(MODEL_PATH)
)

interpreter.allocate_tensors()

input_details = interpreter.get_input_details()
output_details = interpreter.get_output_details()

print("TensorFlow Lite model loaded successfully!")

# Load bird species names
with open(CLASSES_PATH, "r") as file:
    classes = json.load(file)

print(f"Loaded {len(classes)} bird species!")

# Protect interpreter during simultaneous requests
prediction_lock = threading.Lock()


# Homepage
@app.route("/")
def home():
    return render_template("index.html")


# Multiple image prediction API
@app.route("/predict", methods=["POST"])
def predict():

    # Get uploaded images
    images = request.files.getlist("images")

    # Support single-image uploads
    if not images:
        images = request.files.getlist("image")

    if not images or all(image.filename == "" for image in images):
        return jsonify({
            "error": "Please upload at least one image."
        }), 400

    results = []

    for image in images:

        if image.filename == "":
            continue

        try:
            # Read uploaded image
            image_bytes = image.read()

            img = load_img(
                BytesIO(image_bytes),
                target_size=(224, 224)
            )

            # Preprocess image
            img_array = img_to_array(img)
            img_array = np.expand_dims(img_array, axis=0)

            input_dtype = input_details[0]["dtype"]
            img_array = img_array.astype(input_dtype)

            # Run TensorFlow Lite prediction
            with prediction_lock:

                interpreter.set_tensor(
                    input_details[0]["index"],
                    img_array
                )

                interpreter.invoke()

                predictions = interpreter.get_tensor(
                    output_details[0]["index"]
                )[0]

            # Get top 3 predictions
            top_indices = np.argsort(predictions)[::-1][:3]

            top_predictions = []

            for index in top_indices:

                top_predictions.append({
                    "bird": classes[index],
                    "confidence": round(
                        float(predictions[index]) * 100, 2
                    )
                })

            results.append({
                "filename": image.filename,
                "predictions": top_predictions
            })

            print(f"Successfully processed: {image.filename}")

        except Exception as error:

            print(f"Error processing {image.filename}: {error}")

            results.append({
                "filename": image.filename,
                "error": "Could not process this image."
            })

    return jsonify({
        "results": results
    })


# Run Flask application
if __name__ == "__main__":

    app.run(
        host="127.0.0.1",
        port=5001,
        debug=True
    )
