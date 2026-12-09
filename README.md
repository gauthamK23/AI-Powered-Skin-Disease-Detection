# AI-Powered Skin Disease Detection & Clinical Portal

An AI-assisted web application combining skin lesion classification with a clinical portal for patients, doctors, and administrators.

## Features

- CNN-based skin disease classification across 8 classes.
- Patient registration, login, image uploads, and prediction results.
- Doctor dashboard and patient management views.
- Administrative dashboards.
- Google Gemini integration for disease-related information.
- RAG chatbot using LangChain, ChromaDB, BGE embeddings, and Groq-hosted Llama 3.3 70B.

## Technology Stack

- Python, Django
- TensorFlow, Keras, NumPy, Pillow
- Google GenAI
- LangChain, ChromaDB
- Sentence Transformers
- Groq API

## Model Information

- Architecture: Custom 3-block CNN
- Training images: 25,331 dermoscopic images
- Input size: 224 × 224
- Classes: 8
- Training: 10 epochs
- Best validation accuracy: 63.56%

## Download the Pre-trained Model

The trained model file (`skin_model.h5`, approximately 134 MB) is distributed separately through GitHub Releases and is not included in the source repository.

**[Download skin_model.h5 from GitHub Releases (v1.0)](https://github.com/gauthamK23/AI-Powered-Skin-Disease-Detection/releases/download/v1.0/skin_model.h5)**

After downloading, place the file in the `myproject/` directory:

```text
AI-Powered-Skin-Disease-Detection/
├── manage.py
└── myproject/
    └── skin_model.h5
```

The application expects the model at that location.

## Setup

1. Clone the repository.
2. Create and activate a Python virtual environment.
3. Install dependencies using `pip install -r requirements.txt`.
4. Create a `.env` file using `.env.example` and add your own API keys.
5. Download `skin_model.h5` using the link above and place it inside the `myproject/` directory.
6. Run `python manage.py migrate`.
7. Run `python manage.py runserver`.

## Disclaimer

This is an academic and portfolio project. Predictions are experimental and must not replace professional medical diagnosis or treatment.

## Author

**Gautham Kiran**

GitHub: https://github.com/gauthamK23

LinkedIn: https://www.linkedin.com/in/gautham-kiran-a21a6637a/
