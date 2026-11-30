import os
import re

import torch
from transformers import T5ForConditionalGeneration, T5Tokenizer

LOCAL_DIR = "./saved_summary_model"

# Hugging Face model repo
HF_MODEL_ID = os.getenv("MODEL_ID", "shivamdata/t5-summarizer")


def load_model():
    # Computer par local folder ho to wahi, warna Hugging Face se download
    source = LOCAL_DIR if os.path.isdir(LOCAL_DIR) else HF_MODEL_ID
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    tokenizer = T5Tokenizer.from_pretrained(source)
    model = T5ForConditionalGeneration.from_pretrained(source)
    model.to(device)
    model.eval()
    return tokenizer, model, device


def clean_data(text):
    text = re.sub(r"[\r\n]+", " ", text)  # line breaks
    text = re.sub(r"<.*?>", " ", text)    # HTML tags
    text = re.sub(r"\s+", " ", text)      # extra spaces
    return text.strip().lower()


def summarize_dialogue(dialogue, tokenizer, model, device):
    inputs = tokenizer(
        clean_data(dialogue),
        padding="max_length",
        max_length=512,
        truncation=True,
        return_tensors="pt",
    ).to(device)

    with torch.no_grad():
        targets = model.generate(
            input_ids=inputs["input_ids"],
            attention_mask=inputs["attention_mask"],
            max_length=150,
            num_beams=4,
            early_stopping=True,
            use_cache=True,
        )

    return tokenizer.decode(targets[0], skip_special_tokens=True)
