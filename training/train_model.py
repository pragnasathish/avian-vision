
import tensorflow as tf
from pathlib import Path
import matplotlib.pyplot as plt
import json

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

TRAIN_DIR = BASE_DIR / "train"
VALID_DIR = BASE_DIR / "dataset_split" / "valid"
MODEL_DIR = BASE_DIR / "model"
TRAINING_DIR = BASE_DIR / "training"

MODEL_DIR.mkdir(exist_ok=True)

# Check dataset folders
if not TRAIN_DIR.exists():
    raise FileNotFoundError(f"Training folder not found: {TRAIN_DIR}")

if not VALID_DIR.exists():
    raise FileNotFoundError(f"Validation folder not found: {VALID_DIR}")

# Configuration
IMAGE_SIZE = (224, 224)
BATCH_SIZE = 32
EPOCHS = 10
SEED = 42

print("TensorFlow:", tf.__version__)
print("Training folder:", TRAIN_DIR)
print("Validation folder:", VALID_DIR)

# Load training dataset
train_ds = tf.keras.utils.image_dataset_from_directory(
    TRAIN_DIR,
    image_size=IMAGE_SIZE,
    batch_size=BATCH_SIZE,
    label_mode="int",
    shuffle=True,
    seed=SEED
)

# Load NEW validation dataset
valid_ds = tf.keras.utils.image_dataset_from_directory(
    VALID_DIR,
    image_size=IMAGE_SIZE,
    batch_size=BATCH_SIZE,
    label_mode="int",
    shuffle=False
)

class_names = train_ds.class_names

# Verify that class ordering matches
if class_names != valid_ds.class_names:
    raise ValueError("Training and validation class names do not match!")

print("\nNumber of bird species:", len(class_names))
print("Classes:", class_names)

# Save separate class names for V2 model
with open(MODEL_DIR / "classes_v2.json", "w") as f:
    json.dump(class_names, f, indent=4)

# Optimize dataset loading
AUTOTUNE = tf.data.AUTOTUNE

train_ds = train_ds.prefetch(AUTOTUNE)
valid_ds = valid_ds.prefetch(AUTOTUNE)

# Data augmentation
data_augmentation = tf.keras.Sequential([
    tf.keras.layers.RandomFlip("horizontal"),
    tf.keras.layers.RandomRotation(0.05),
    tf.keras.layers.RandomZoom(0.1)
])

# Load pretrained MobileNetV2
print("\nLoading MobileNetV2...")

base_model = tf.keras.applications.MobileNetV2(
    input_shape=(224, 224, 3),
    include_top=False,
    weights="imagenet"
)

base_model.trainable = False

# Build model
inputs = tf.keras.Input(shape=(224, 224, 3))

x = data_augmentation(inputs)
x = tf.keras.applications.mobilenet_v2.preprocess_input(x)
x = base_model(x, training=False)
x = tf.keras.layers.GlobalAveragePooling2D()(x)
x = tf.keras.layers.Dropout(0.3)(x)

outputs = tf.keras.layers.Dense(
    len(class_names),
    activation="softmax"
)(x)

model = tf.keras.Model(inputs, outputs)

# Compile model
model.compile(
    optimizer=tf.keras.optimizers.Adam(learning_rate=0.001),
    loss="sparse_categorical_crossentropy",
    metrics=["accuracy"]
)

# Save best V2 model separately
checkpoint = tf.keras.callbacks.ModelCheckpoint(
    filepath=str(MODEL_DIR / "bird_model_v2.keras"),
    monitor="val_accuracy",
    save_best_only=True,
    verbose=1
)

# Early stopping
early_stopping = tf.keras.callbacks.EarlyStopping(
    monitor="val_loss",
    patience=3,
    restore_best_weights=True
)

# Train model
print("\nStarting V2 bird recognition training...")

history = model.fit(
    train_ds,
    validation_data=valid_ds,
    epochs=EPOCHS,
    callbacks=[checkpoint, early_stopping]
)

# Save V2 training history
history_data = {
    key: [float(v) for v in values]
    for key, values in history.history.items()
}

with open(TRAINING_DIR / "training_history_v2.json", "w") as f:
    json.dump(history_data, f, indent=4)

# Plot accuracy
plt.figure(figsize=(10, 5))

plt.plot(history.history["accuracy"], label="Training Accuracy")
plt.plot(history.history["val_accuracy"], label="Validation Accuracy")

plt.title("Bird Recognition V2 - Accuracy")
plt.xlabel("Epoch")
plt.ylabel("Accuracy")
plt.legend()
plt.grid()

plt.savefig(TRAINING_DIR / "accuracy_v2.png")
plt.close()

# Plot loss
plt.figure(figsize=(10, 5))

plt.plot(history.history["loss"], label="Training Loss")
plt.plot(history.history["val_loss"], label="Validation Loss")

plt.title("Bird Recognition V2 - Loss")
plt.xlabel("Epoch")
plt.ylabel("Loss")
plt.legend()
plt.grid()

plt.savefig(TRAINING_DIR / "loss_v2.png")
plt.close()

print("\n========== V2 TRAINING COMPLETED ==========")

print("Best validation accuracy:",
      max(history.history["val_accuracy"]) * 100, "%")

print("V2 model saved at:", MODEL_DIR / "bird_model_v2.keras")
print("V2 class names saved at:", MODEL_DIR / "classes_v2.json")
print("V2 training history and graphs saved.")
