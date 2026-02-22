Vision Language Story & Knowledge Generator
📌 Project Overview

This project is an AI-based system that understands images and generates meaningful outputs such as:

Image caption

Short creative story

Related Wikipedia information

Answers to questions about the image

Translation into multiple languages

Audio narration of the story

It combines Computer Vision and Natural Language Processing in one system.

🎯 What This Project Does

When a user uploads an image:

The system analyzes the image.

It generates a caption describing the image.

It creates a short story based on the caption.

It fetches related information from Wikipedia.

It allows users to ask questions about the image.

It translates the story into other languages.

It converts the story into audio.

🛠 Technologies Used

Python

Streamlit (for user interface)

Transformers Library

BLIP Model (for image captioning)

GPT-2 (for story generation)

Wikipedia API

Google Translate API

gTTS (for audio generation)

📂 Project Structure

Vision_Language_Story_Generator
│
├── app.py
├── requirements.txt
├── models/
├── engines/
└── outputs/

📦 Required Packages

Install the following packages:

numpy==1.26.4

torch

torchvision

transformers

streamlit

pillow

wikipedia

googletrans==4.0.0-rc1

gtts

🚀 Installation Steps
Step 1: Open Terminal and Go to Project Folder

cd Vision_Language_Story_Generator

Step 2: Create Virtual Environment

python -m venv venv

Step 3: Activate Virtual Environment

Windows:

venv\Scripts\activate

Step 4: Install NumPy

pip install numpy==1.26.4

Step 5: Install Required Packages

pip install torch torchvision transformers streamlit pillow wikipedia googletrans==4.0.0-rc1 gtts

Step 6: Run the Application

streamlit run app.py

Open in browser:

http://localhost:8501

✅ Advantages

Combines image and text processing

Interactive system

Supports multiple languages

Includes audio output

Good project for AI portfolio

⚠ Limitations

Story quality depends on GPT-2 model

Requires internet for first-time model download

Large models require good system memory

🔮 Future Improvements

Better story generation using advanced models

Add emotion-based storytelling

Add chatbot interaction

Deploy as web application

📌 Conclusion

This project demonstrates how images can be converted into text, knowledge, and audio using AI techniques. It is a complete multimodal AI system combining Computer Vision and Natural Language Processing.
