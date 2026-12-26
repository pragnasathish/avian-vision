# 🐦 AVIAN VISION
### AI-Powered Bird Identification System

AVIAN VISION is an AI-powered bird identification project designed to identify bird species using digital images. The project uses deep learning and computer vision to classify bird images and display the predicted species along with confidence scores.

The project is being developed with the goal of combining image-based and audio-based bird identification into one application.

---

## 📌 Project Overview

Bird identification can be challenging, especially when many species have similar physical characteristics. AVIAN VISION aims to make this process easier through artificial intelligence.

The current implementation focuses on **image-based bird recognition**, using a trained deep learning model to identify 25 bird species.

An audio-based recognition module is planned for integration as a separate component.

## 📸 Application Screenshots

### Home Page
![Home Page](screenshots/home.png)

### Bird Identification Results
![Identification Results](screenshots/identification-result.png)

### Species Library
![Species Library](screenshots/species-library.png)

### Additional Application View
![Additional View](screenshots/extra-view.png)

## ✨ Features

### Image Recognition
- Upload one or multiple bird images.
- Identify bird species using a trained deep learning model.
- Display the top 3 predicted species.
- Show prediction confidence scores.
- Preview and remove selected images.
- User-friendly web interface.

### Species Library
- Browse the supported bird species.
- View scientific names and descriptions.
- Explore habitat information.
- View bird images and approximate lifespan information.

### Planned Integration
- Audio-based bird recognition.
- Combined image and audio identification.
- Unified interface for both recognition modules.

## 🛠️ Technologies Used

| Component | Technology |
|---|---|
| Programming Language | Python |
| Deep Learning | TensorFlow / Keras |
| Pre-trained Model | MobileNetV2 |
| Model Deployment | TensorFlow Lite |
| Backend | Flask |
| Frontend | HTML, CSS, JavaScript |
| Image Processing | Pillow |
| Development Environment | VS Code |

## 🧠 Image Recognition Model

The image recognition module uses **MobileNetV2**, a convolutional neural network architecture pretrained on ImageNet.

The model was adapted using transfer learning to classify 25 bird species.

**Model configuration:**
- Input image size: 224 × 224 pixels
- Number of output classes: 25
- Classification layer: Softmax
- Model formats: Keras (`.keras`) and TensorFlow Lite (`.tflite`)

### Model Performance

| Metric | Result |
|---|---|
| Validation Accuracy | 92.20% |
| Test Accuracy | 94.27% |
| Test Precision (Macro) | 94.44% |
| Test Recall (Macro) | 94.27% |
| Test F1-Score (Macro) | 94.26% |

*Note: The reported test set was split from the original validation dataset used during model development. It should not be interpreted as a completely independent external evaluation.*

## 📂 Project Structure

```text
AVIAN-VISION/
│
├── app.py
│
├── model/
│   ├── bird_model_v2.keras
│   ├── bird_model_v2.tflite
│   └── classes_v2.json
│
├── static/
│   ├── script.js
│   ├── style.css
│   └── species_images/
│
├── templates/
│   └── index.html
│
├── training/
│   └── Model training and evaluation scripts
│
├── download_remaining.py
├── download_species_images.py
│
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/pragnasathish/avian-vision.git
```

### 2. Navigate to the project directory

```bash
cd avian-vision
```

### 3. Create a virtual environment

```bash
python3 -m venv venv
```

### 4. Activate the virtual environment

For macOS / Linux:

```bash
source venv/bin/activate
```

For Windows:

```bash
venv\Scripts\activate
```

### 5. Install the required dependencies

Install the packages required by the application:

```bash
pip install flask tensorflow numpy pillow
```

If additional dependencies are required by your local environment, install those as well.
## 6. Run the Application

Run the following command:

```bash
python app.py
```

Open the following URL in your browser:

`http://127.0.0.1:5001`

The application should now be running locally.

## 🚀 How It Works

1. The user uploads one or more bird images.
2. The Flask backend receives the uploaded images.
3. Images are preprocessed to match the model's input requirements.
4. The TensorFlow Lite model performs inference.
5. The application obtains the predicted bird species and confidence scores.
6. The top 3 predictions are displayed on the frontend.

## 🔮 Future Enhancements

- Integrate audio-based bird recognition.
- Combine image and audio predictions into a unified system.
- Expand the bird species dataset.
- Improve model generalization and evaluation.
- Explore deployment on mobile devices.

## 👩‍💻 Project Development

**Project Name:** AVIAN VISION

**Project Type:** AI / Machine Learning / Computer Vision

**Image Recognition Module:** Pragna Sathish

**Audio Recognition Module:** Under development and planned for integration.

## 📄 License

This project is developed for academic and educational purposes. Dataset and image assets may have separate licensing and attribution requirements.
