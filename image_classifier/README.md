# AI Image Classifier

## Overview

AI Image Classifier is a Python web application that lets users upload a JPG or PNG image and classify it using a pre-trained MobileNetV2 model. The application uses ImageNet-trained weights and returns the top three predicted labels with confidence scores.

The project provides a simple Streamlit interface for selecting an image, previewing it, and starting classification. It demonstrates image preprocessing, transfer learning inference, and interactive AI application development.

## Features

- Upload JPG or PNG image files through the browser.
- Preview the uploaded image in the application.
- Resize uploaded images to 224 × 224 pixels.
- Preprocess images for MobileNetV2.
- Display the top three ImageNet predictions and confidence percentages.
- Cache the loaded model in the Streamlit session to avoid repeated initialization.
- Display an error message when image classification fails.

## Tech Stack

- **Programming language:** Python 3.14
- **Web application framework:** Streamlit
- **AI/ML framework:** TensorFlow 2 and Keras
- **Computer vision and image processing:** OpenCV and Pillow
- **Numerical processing:** NumPy
- **AI model:** MobileNetV2 with ImageNet weights
- **Package and environment management:** uv
- **Build backend:** `uv_build`

## Project Structure

```text
image_classifier/
├── main.py
├── pyproject.toml
├── .python-version
├── requirement.txt
├── uv.lock
├── README.md
├── .gitignore
└── src/
    └── image_classifier/
        └── __init__.py
```

- `main.py` — Contains the Streamlit interface and image classification workflow.
- `pyproject.toml` — Defines project metadata, Python requirements, dependencies, and the package entry point.
- `.python-version` — Pins the project to Python 3.14.
- `requirement.txt` — Contains a pinned package list exported from the environment.
- `uv.lock` — Locks dependency versions for reproducible `uv` installations.
- `src/image_classifier/__init__.py` — Defines the package entry-point function.
- `.gitignore` — Excludes Python caches and virtual environments from source control.

## How It Works

1. The application starts a Streamlit server and displays the AI Image Classifier page.
2. The user uploads a JPG or PNG image using the file uploader.
3. Streamlit displays the selected image as a preview.
4. When the user clicks **Classify**, the application opens the uploaded image with Pillow and converts it to RGB.
5. OpenCV resizes the image to 224 × 224 pixels.
6. Keras's MobileNetV2 preprocessing function prepares the pixel values for the model.
7. The processed image is expanded to a batched NumPy array and passed to MobileNetV2.
8. The model produces prediction scores, which Keras decodes into ImageNet class names.
9. The application displays the top three labels and confidence scores.
10. If an exception occurs during classification, the application returns an error message instead of predictions.

On its first use, the application loads MobileNetV2 with `weights="imagenet"`. The model is cached with `st.cache_resource` so it is not reloaded for every Streamlit rerun.

## Installation and Setup

### Prerequisites

- Python 3.14
- uv package manager
- Internet access for downloading dependencies and the ImageNet model weights on first use

### Clone the Repository

```bash
git clone <repository-url>
cd <repository-folder>/image_classifier
```

Replace `<repository-url>` and `<repository-folder>` with the repository details.

### Install Dependencies

From the `image_classifier` project directory, install the locked dependencies with uv:

```bash
uv sync
```

The project requires no API key or `.env` file. MobileNetV2 loads directly through TensorFlow/Keras using the configured ImageNet weights.

### Alternative Requirements File

A pinned `requirement.txt` file is also included. If you choose to use pip instead of uv:

```bash
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirement.txt
```

## Running the Project

Run the Streamlit application from the project directory:

```bash
uv run streamlit run main.py
```

Streamlit will print a local URL in the terminal, usually:

```text
http://localhost:8501
```

Open that URL in a browser, upload an image, and click **Classify**.

## Screenshots

No application screenshots are currently stored in this project.

To add screenshots later, create a `screenshots/` folder, place the images inside it, and reference them here, for example:

```markdown
![Application interface](screenshots/application.png)
![Classification result](screenshots/result.png)
```

## Learning Outcomes

- Loading and using a pre-trained image classification model.
- Applying MobileNetV2 preprocessing and ImageNet label decoding.
- Resizing and converting images with OpenCV and Pillow.
- Building a Python AI application with Streamlit.
- Using NumPy for model input dimensions.
- Caching model resources to improve repeated application interactions.
- Managing a Python environment and locked dependencies with uv.

## Future Improvements

The following are proposed ideas, not currently implemented features:

- Add support for JPEG variations and additional image formats.
- Add a confidence threshold control.
- Allow users to inspect all model predictions rather than only the top three.
- Add drag-and-drop styling and clearer upload validation.
- Add automated tests for image preprocessing and prediction handling.
- Add a fallback for offline model use.
- Add an option to select between multiple pre-trained models.

## Author

**Bajpai Mayank**