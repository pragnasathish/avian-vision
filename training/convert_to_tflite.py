
import tensorflow as tf
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = BASE_DIR / "model" / "bird_model_v2.keras"
TFLITE_PATH = BASE_DIR / "model" / "bird_model_v2.tflite"

print("Loading V2 Keras model...")

model = tf.keras.models.load_model(MODEL_PATH)

print("Model loaded successfully!")
print("\nConverting to TensorFlow Lite...")

converter = tf.lite.TFLiteConverter.from_keras_model(model)

tflite_model = converter.convert()

with open(TFLITE_PATH, "wb") as f:
    f.write(tflite_model)

print("\n========== CONVERSION COMPLETED ==========")
print("TensorFlow Lite model saved at:", TFLITE_PATH)
print(f"Model size: {TFLITE_PATH.stat().st_size / (1024 * 1024):.2f} MB")

# Verify the converted model
print("\nVerifying TensorFlow Lite model...")

interpreter = tf.lite.Interpreter(model_path=str(TFLITE_PATH))
interpreter.allocate_tensors()

input_details = interpreter.get_input_details()
output_details = interpreter.get_output_details()

print("Input shape:", input_details[0]["shape"])
print("Output shape:", output_details[0]["shape"])

print("\nTensorFlow Lite model verified successfully!")
