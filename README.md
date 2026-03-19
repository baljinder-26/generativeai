🚀 Generative AI & NLP Tasks

This repository contains multiple tasks covering NLP preprocessing, deep learning, transformers, Hugging Face, LangChain, and FastAPI.

📌 Task 1 — NLP Preprocessing & Vectorization
✅ Features:

Text preprocessing:
Lowercasing
Removing punctuation
Tokenization
Stemming
Vectorization:
Bag of Words (BoW)
TF-IDF
▶️ Run:

Open task1.ipynb → Press Ctrl + Enter

📊 Explanation:

BoW (Bag of Words): Counts how many times each word appears in a document.

TF-IDF: Assigns importance to words based on frequency in a document and rarity across documents.

📌 Task 2 — Deep Learning Basics
✅ Features:

Tokenization of text

Conversion to sequences

Padding sequences

Neural Network using Keras:

Embedding Layer

Dense Layer

📊 Output:

Model Summary

Accuracy

▶️ Run:

Open task2.ipynb

📊 Explanation:

Why use Embedding Layer instead of raw numbers?

Raw numbers don’t capture meaning and create false relationships.

Embeddings convert words into dense vectors where similar words are closer.

This improves semantic understanding and model performance.

📌 Task 4 — Transformers
✅ Features:

Uses transformers library

Loads pretrained model

Performs:

Text Summarization OR

Question Answering

▶️ Run:

QA → task4_question.py

Summarization → task4_summarise.py

UI → task4_summarise_streamlit.py

📊 Explanation:

Why are Transformers better than RNNs?

Process words in parallel → faster training

Capture long-range dependencies better than RNNs

📌 Task 5 — Hugging Face Integration
✅ Features:

Authentication using Hugging Face token

Load pretrained model from Hugging Face Hub

Perform inference on text

Handles long input text

▶️ Run:

Open task5.ipynb

📊 Output:

Sentiment / Summary prediction

📊 Explanation:

Why use pretrained models?

Saves time and computational resources

Trained on large datasets → better performance

Can be fine-tuned with smaller data

📌 Task 6 — LangChain Prompt Chain
✅ Features:

Uses PromptTemplate

Accepts user-defined topic

Generates LLM response

▶️ Run:

task6.py (uses LLaMA3 via Ollama)

📊 Explanation:

Role of PromptTemplate in LangChain:

Creates structured prompts with placeholders

Enables reusable and consistent prompt generation

📌 Task 7 — LangChain Memory Chatbot
✅ Features:

Chatbot using LangChain

Uses ConversationBufferMemory

Maintains chat history

▶️ Run:

task7.py

📊 Explanation:

Why is memory important in chat systems?

Maintains conversation context

Enables coherent and personalized responses

📌 Task 9 — FastAPI Integration
✅ Features:

FastAPI application

Endpoints:

/chat → Generate response

/summarize → Summarize text

Integration:

Gemini API (chat)

LLaMA3 via Ollama (summarization)

▶️ Run:
uvicorn task9:app --reload
📊 Explanation:

Why are APIs important in AI applications?

Enable communication between frontend and AI models

Allow scalability and integration into real-world systems

Make AI services accessible over the web

⚙️ Setup Instructions

Clone the repository:

git clone <your-repo-url>
cd generativeai

Install dependencies:

pip install -r requirements.txt

Add your API keys in .env:

HUGGINGFACE_TOKEN=your_token_here
GEMINI_API_KEY=your_key_here
🔐 Important Note

Do NOT upload .env file to GitHub

Use .env.example instead for sharing structure
