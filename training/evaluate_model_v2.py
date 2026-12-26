
import tensorflow as tf
import numpy as np
import json
from pathlib import Path
import matplotlib.pyplot as plt
from sklearn.metrics import classification_report, confusion_matrix, ConfusionMatrixDisplay

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

TEST_DIR = BASE_DIR / "dataset_split" / "test"
MODEL_PATH = BASE_DIR / "model" / "bird_model_v2.keras"
CLASSES_PATH = BASE_DIR / "model" / "classes_v2.json"
OUTPUT_DIR = BASE_DIR / "training"

# Configuration
IMAGE_SIZE = (224, 224)
BATCH_SIZE = 32

print("Loading V2 model...")

model = tf.keras.models.load_model(MODEL_PATH)

with open(CLASSES_PATH, "r") as f:
    class_names = json.load(f)

print("Model loaded successfully!")
print("Number of species:", len(class_names))

# Load held-out test dataset
test_ds = tf.keras.utils.image_dataset_from_directory(
    TEST_DIR,
    image_size=IMAGE_SIZE,
    batch_size=BATCH_SIZE,
    label_mode="int",
    shuffle=False
)

if test_ds.class_names != class_names:
    raise ValueError("Test class order does not match model class order!")

# Evaluate model
print("\nEvaluating on held-out test images...")

test_loss, test_accuracy = model.evaluate(test_ds, verbose=1)

print("\n========== TEST RESULTS ==========")
print(f"Test Accuracy: {test_accuracy * 100:.2f}%")
print(f"Test Loss: {test_loss:.4f}")

# Collect actual labels and predictions
y_true = []
y_pred = []

for images, labels in test_ds:
    predictions = model.predict(images, verbose=0)
    predicted_labels = np.argmax(predictions, axis=1)

    y_true.extend(labels.numpy())
    y_pred.extend(predicted_labels)

# Classification report
report = classification_report(
    y_true,
    y_pred,
    target_names=class_names,
    digits=4,
    zero_division=0
)

print("\n========== CLASSIFICATION REPORT ==========")
print(report)

with open(OUTPUT_DIR / "classification_report_v2.txt", "w") as f:
    f.write(report)

# Confusion matrix
cm = confusion_matrix(
    y_true,
    y_pred,
    labels=range(len(class_names))
)

fig, ax = plt.subplots(figsize=(18, 16))

display = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=class_names
)

display.plot(
    ax=ax,
    xticks_rotation=90,
    cmap="Blues",
    colorbar=False
)

plt.title("Bird Recognition V2 - Test Confusion Matrix")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "confusion_matrix_v2.png", dpi=200)
plt.close()

print("\nSaved:")
print("classification_report_v2.txt")
print("confusion_matrix_v2.png")
print("\nV2 test evaluation completed!")
