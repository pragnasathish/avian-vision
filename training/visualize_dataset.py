
import tensorflow as tf
import matplotlib.pyplot as plt
from pathlib import Path

# Dataset location
BASE_DIR = Path(__file__).resolve().parent.parent
TRAIN_DIR = BASE_DIR / "train"

# Image settings
IMAGE_SIZE = (224, 224)
BATCH_SIZE = 32

# Load dataset
dataset = tf.keras.utils.image_dataset_from_directory(
    TRAIN_DIR,
    image_size=IMAGE_SIZE,
    batch_size=BATCH_SIZE,
    shuffle=True
)

class_names = dataset.class_names

# Get one batch
images, labels = next(iter(dataset))

# Display 12 images
plt.figure(figsize=(14, 10))

for i in range(12):
    plt.subplot(3, 4, i + 1)

    plt.imshow(images[i].numpy().astype("uint8"))

    bird_name = class_names[labels[i].numpy()]

    plt.title(bird_name)
    plt.axis("off")

plt.tight_layout()

# Save preview
output_path = BASE_DIR / "training" / "dataset_preview.png"

plt.savefig(output_path, dpi=150)

print("Preview saved successfully!")
print("Location:", output_path)

plt.show()
