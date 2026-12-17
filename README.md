# AI Customer Feedback Analyser

A beginner-friendly Streamlit app that uses a Hugging Face Transformers sentiment-analysis pipeline to classify customer reviews as positive or negative.

## Features

- Analyse one review and view its sentiment and confidence score.
- Upload a CSV file and analyse every non-empty review in its `review` column.
- View the CSV results in a table, including sentiment and confidence columns.
- See the total, positive, and negative review counts for the non-empty reviews.

## Requirements

- Python 3
- Git
- An internet connection the first time the app loads its Hugging Face model

The app uses Streamlit, Transformers, pandas, and PyTorch.

## Clone and run on Windows

Replace `<repository-url>` with the Git URL for this project:

```powershell
git clone https://github.com/AkilaRaju/AI-Feedback-Analyser.git
cd AI-Feedback-Analyser
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install streamlit transformers pandas torch
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Streamlit will print a local URL (usually `http://localhost:8501`) where you can use the app.

## Using the app

### Analyse one review

1. Enter a review in the **Customer review** text area.
2. Select **Analyse**.
3. Read the sentiment label and confidence score.

### Analyse reviews from a CSV

Upload a `.csv` file in the CSV section. It must contain a column named `review`. For example:

```csv
review,source
"The delivery was quick and the product is great.",Website
"Customer support did not respond to my issue.",Email
```

Empty or whitespace-only reviews are skipped. The results table retains the original columns and adds `sentiment` and `confidence`. Confidence values in the table are model scores from 0 to 1. The displayed review counts include only non-empty reviews.

## Troubleshooting

- **The model takes time to load:** Transformers downloads the model on first use, so an internet connection is needed.
- **PyTorch cannot load:** Some Windows environments block PyTorch DLLs with Application Control. Use a Python environment where PyTorch is permitted. If PyTorch has already failed to import, restart the Streamlit process before trying again.
