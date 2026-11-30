# AI Text Summarizer

T5 model se text summary. Do interface hain:

- `streamlit_app.py`: Streamlit Community Cloud par deploy ke liye
- `main.py` + `templates/index.html`: Flask version (original design)

Model weights is repo mein nahi hain (GitHub 100 MB se badi file block karta hai).
Woh Hugging Face model repo se load hote hain.

## 1. Model Hugging Face par upload karein
1. huggingface.co par account banayein, phir New > Model, naam `t5-summarizer`, Public.
2. Files > Add file > Upload files: `saved_summary_model` folder ki **saari files**
   daalein (`model.safetensors` zaroor).
3. `summarizer.py` mein model ID `shivamdata/t5-summarizer` set hai.

## 2. Code GitHub par upload karein
GitHub par nayi repo `text-summarizer` banayein, phir is folder mein:

    git init
    git add .
    git commit -m "Initial commit"
    git branch -M main
    git remote add origin https://github.com/YOUR-GITHUB-USERNAME/text-summarizer.git
    git push -u origin main

## 3. Deploy
1. share.streamlit.io par GitHub se sign in karein.
2. Create app > apni repo, branch `main`, main file `streamlit_app.py`.
3. Advanced settings mein Python 3.12 chunein, phir Deploy.

GitHub par push karne se app apne aap update ho jaata hai.

## Local run (Flask)
`saved_summary_model` folder yahan rakhein, phir:

    pip install -r requirements.txt
    python main.py
