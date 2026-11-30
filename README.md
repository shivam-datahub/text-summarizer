# 📝 AI Text Summarizer

A web app that summarizes conversations and text using a T5 Transformer model.

🔗 **Live Demo:** https://text-summarizer-sm.streamlit.app/

🤗 **Model:** https://huggingface.co/shivamdata/t5-summarizer

## Features

- Summarizes conversations and short text
- Streamlit web app (deployed)
- Flask version with a custom HTML interface
- Model is loaded from Hugging Face Hub

## Tech Stack

Python, PyTorch, Hugging Face Transformers, T5, Streamlit, Flask

## How It Works

1. **Clean:** removes line breaks, HTML tags and extra spaces, then lowercases the text
2. **Tokenize:** converts text into tokens (maximum 512)
3. **Generate:** the T5 model creates the summary using beam search
4. **Decode:** converts tokens back into text

## Project Structure

```
text-summarizer/
├── streamlit_app.py      # Streamlit app
├── main.py               # Flask app
├── summarizer.py         # Model loading and summarization
├── templates/
│   └── index.html        # Flask UI
├── requirements.txt
└── README.md
```

## Run Locally

```bash
git clone https://github.com/shivam-datahub/text-summarizer.git
cd text-summarizer
pip install -r requirements.txt
streamlit run streamlit_app.py
```

For the Flask version, run `python main.py` and open http://localhost:5000

## Limitations

- Input longer than 512 tokens is cut off
- Summaries may copy sentences or miss details
- Output is in lowercase
