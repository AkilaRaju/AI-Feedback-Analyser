# AI Customer Feedback Analyser

An AI-powered web application built using **Python, Streamlit, and Hugging Face Transformers** to analyse customer reviews and classify them as positive or negative.

The application supports both individual review analysis and bulk sentiment analysis using CSV files.

## Features

- **Single Review Analysis:** Enter a customer review and predict whether the sentiment is positive or negative.
- **Confidence Score:** Display the model's confidence score for each prediction.
- **Bulk Review Analysis:** Upload a CSV file to analyse multiple customer reviews at once.
- **Sentiment Results:** View predictions alongside the original customer reviews.
- **Sentiment Summary:** Get the total number of reviews classified as positive and negative.
- **CSV Support:** Analyse reviews directly from uploaded CSV files.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application interface |
| Hugging Face Transformers | Pre-trained sentiment analysis pipeline |
| PyTorch | Deep learning framework |
| Pandas | CSV processing and data manipulation |

## Project Requirements

Before running the application, install:

- Python 3
- Git
- Internet connection (required for the initial model download)

## Installation and Setup

Follow these steps to run the project on Windows.

### 1. Clone the Repository

Open PowerShell or your VS Code terminal:

```powershell
git clone https://github.com/AkilaRaju/AI-Feedback-Analyser.git
```

### 2. Navigate to the Project Folder

```powershell
cd AI-Feedback-Analyser
```

### 3. Create a Virtual Environment

```powershell
python -m venv .venv
```

### 4. Upgrade pip

```powershell
.\.venv\Scripts\python.exe -m pip install --upgrade pip
```

### 5. Install Required Dependencies

```powershell
.\.venv\Scripts\python.exe -m pip install streamlit transformers pandas torch
```

### 6. Run the Application

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py
```

### 7. Access the Application

Once the application starts, open the following URL in your browser:

http://localhost:8501

## How to Use

### 1. Analyse an Individual Review

1. Enter a customer review in the **Customer Review** text area.
2. Click the **Analyse** button.
3. View the predicted sentiment.
4. Check the confidence score displayed by the model.

### 2. Analyse Multiple Reviews Using CSV

1. Prepare a CSV file containing customer reviews.
2. Ensure that the file contains a column named `review`.
3. Upload the CSV file through the application.
4. The application analyses all non-empty reviews.
5. View the results in a table.

**Example CSV:**

```csv
review,source
"The delivery was quick and the product is great.",Website
"Customer support did not respond to my issue.",Email
"The product quality exceeded my expectations.",Mobile App
"The service was disappointing and the delivery was late.",Website
```

### 3. View Sentiment Summary

After analysing the CSV file, the application displays:

- Total number of valid reviews.
- Number of positive reviews.
- Number of negative reviews.

The results table retains the original CSV columns and adds:

- `sentiment` – Predicted sentiment label.
- `confidence` – Model confidence score between 0 and 1.

Empty and whitespace-only reviews are excluded from the analysis and summary counts.

## Troubleshooting

**1. Model takes a long time to load**

The Hugging Face Transformers pipeline downloads its pre-trained model during the first run. Ensure that you have an active internet connection.

**2. PyTorch installation or DLL errors**

Some Windows environments may block PyTorch DLLs through Application Control policies.

Try running the application in an environment where PyTorch is permitted. If PyTorch fails to load, restart the terminal and Streamlit process after resolving the issue.

**3. Missing dependencies**

Install the required packages again:

```powershell
python -m pip install streamlit transformers pandas torch
```

**4. Application does not start**

Verify that:
- You are inside the correct project directory.
- `app.py` exists in the project root.
- All required dependencies are installed.

## Future Improvements

- Add neutral sentiment classification.
- Support additional file formats.
- Add sentiment distribution charts.
- Generate downloadable analysis reports.
- Improve model performance on domain-specific customer reviews.

## Author

**Akila Raju**

GitHub: https://github.com/AkilaRaju

---

*This project demonstrates the practical application of Natural Language Processing (NLP) and pre-trained Transformer models for automated customer feedback analysis.*
