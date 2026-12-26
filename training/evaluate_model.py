
import tensorflow as tf
import numpy as np
import json
import matplotlib.pyplot as plt

from pathlib import Path
from sklearn.metrics import (
    classification_report,
    confusion_matrix,
    ConfusionMatrixDisplay
)

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

VALID_DIR = BASE_DIR / "valid"
MODEL_PATH = BASE_DIR / "model" / "bird_model.keras"
MODEL_DIR = BASE_DIR / "model"
TRAINING_DIR = BASE_DIR / "training"

# Settings
IMAGE_SIZE = (224, 224)
BATCH_SIZE = 32

print("Loading trained bird model...")

# Load best saved model
model = tf.keras.models.load_model(MODEL_PATH)

# Load class names
with open(MODEL_DIR / "classes.json", "r") as f:
    class_names = json.load(f)

# Load validation dataset
valid_ds = tf.keras.utils.image_dataset_from_directory(
    VALID_DIR,
    image_size=IMAGE_SIZE,
    batch_size=BATCH_SIZE,
    label_mode="int",
    shuffle=False
)

print("\nGenerating predictions...")

# Actual labels
y_true = np.concatenate([
    labels.numpy() for images, labels in valid_ds
])

# Predicted probabilities
predictions = model.predict(valid_ds)

# Predicted class indices
y_pred = np.argmax(predictions, axis=1)

# Calculate confusion matrix
cm = confusion_matrix(
    y_true,
    y_pred,
    labels=np.arange(len(class_names))
)

# Classification report
report = classification_report(
    y_true,
    y_pred,
    labels=np.arange(len(class_names)),
    target_names=class_names,
    digits=4,
    zero_division=0
)

print("\n========== CLASSIFICATION REPORT ==========")
print(report)

# Save classification report
with open(TRAINING_DIR / "classification_report.txt", "w") as f:
    f.write(report)

# Plot confusion matrix
plt.figure(figsize=(20, 18))

disp = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=class_names
)

disp.plot(
    cmap="Blues",
    xticks_rotation=90,
    values_format="d",
    ax=plt.gca(),
    colorbar=False
)

plt.title("Bird Recognition - Confusion Matrix")
plt.tight_layout()

plt.savefig(
    TRAINING_DIR / "confusion_matrix.png",
    dpi=200,
    bbox_inches="tight"
)

plt.close()

# Overall accuracy
accuracy = np.mean(y_true == y_pred)

print("\nOverall validation accuracy:", round(accuracy * 100, 2), "%")

print("\nEvaluation completed!")
print("Classification report saved.")
print("Confusion matrix saved.")
