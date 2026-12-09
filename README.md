\# AI-Powered Skin Disease Detection \& Clinical Portal



An AI-assisted web application combining skin lesion classification with a clinical portal for patients, doctors, and administrators.



\## Features



\- CNN-based skin disease classification across 8 classes.

\- Patient registration, login, image uploads, and prediction results.

\- Doctor dashboard and patient management views.

\- Administrative dashboards.

\- Google Gemini integration for disease-related information.

\- RAG chatbot using LangChain, ChromaDB, BGE embeddings, and Groq-hosted Llama 3.3 70B.



\## Technology Stack



\- Python, Django

\- TensorFlow, Keras, NumPy, Pillow

\- Google GenAI

\- LangChain, ChromaDB

\- Sentence Transformers

\- Groq API



\## Model Information



\- Architecture: CNN

\- Training images: 25,331 dermoscopic images

\- Input size: 224 × 224

\- Classes: 8

\- Training: 10 epochs

\- Best validation accuracy: 63.56%



\## Setup



1\. Clone the repository.

2\. Create and activate a Python virtual environment.

3\. Install dependencies using `pip install -r requirements.txt`.

4\. Create a `.env` file using `.env.example` and add your own API keys.

5\. Place `skin\_model.h5` inside the `myproject/` directory.

6\. Run `python manage.py migrate`.

7\. Run `python manage.py runserver`.



\## Disclaimer



This is an academic and portfolio project. Predictions are experimental and must not replace professional medical diagnosis or treatment.



\## Author



\*\*Gautham Kiran\*\*



GitHub: https://github.com/gauthamK23



LinkedIn: https://www.linkedin.com/in/gauth-kiran-a21a6637a/

