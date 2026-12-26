
import random
import shutil
from pathlib import Path

# Original validation dataset
SOURCE_DIR = Path("valid")

# New validation and test folders
OUTPUT_DIR = Path("dataset_split")

NEW_VALID_DIR = OUTPUT_DIR / "valid"
TEST_DIR = OUTPUT_DIR / "test"

# Split settings
TEST_RATIO = 0.20
RANDOM_SEED = 42

random.seed(RANDOM_SEED)

# Check source folder
if not SOURCE_DIR.exists():
    raise FileNotFoundError("Original valid folder not found!")

if OUTPUT_DIR.exists():
    raise FileExistsError(
        "dataset_split already exists. "
        "Do not overwrite it automatically."
    )

classes = sorted(
    folder.name
    for folder in SOURCE_DIR.iterdir()
    if folder.is_dir()
)

if len(classes) != 25:
    raise ValueError(
        f"Expected 25 classes, found {len(classes)}"
    )

total_valid = 0
total_test = 0

for class_name in classes:

    source_class = SOURCE_DIR / class_name

    images = sorted(
        file for file in source_class.iterdir()
        if file.is_file()
        and file.suffix.lower() in {
            ".jpg", ".jpeg", ".png"
        }
    )

    random.shuffle(images)

    test_count = round(len(images) * TEST_RATIO)

    test_images = images[:test_count]
    valid_images = images[test_count:]

    new_valid_class = NEW_VALID_DIR / class_name
    test_class = TEST_DIR / class_name

    new_valid_class.mkdir(parents=True, exist_ok=True)
    test_class.mkdir(parents=True, exist_ok=True)

    # Copy images; never move originals
    for image in valid_images:
        shutil.copy2(image, new_valid_class / image.name)

    for image in test_images:
        shutil.copy2(image, test_class / image.name)

    total_valid += len(valid_images)
    total_test += len(test_images)

    print(
        f"{class_name}: "
        f"Validation={len(valid_images)}, "
        f"Test={len(test_images)}"
    )

print("\n========== DATASET SPLIT COMPLETED ==========")
print(f"Classes: {len(classes)}")
print(f"New validation images: {total_valid}")
print(f"New test images: {total_test}")
print(f"Original images preserved in: {SOURCE_DIR}")
