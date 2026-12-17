import streamlit as st
import pandas as pd

@st.cache_resource
def load_sentiment_analyser():
    try:
        from transformers import pipeline

        return pipeline("sentiment-analysis"), None
    except (ImportError, OSError, RuntimeError) as error:
        return None, f"{type(error).__name__}: {error}"


st.title("AICustomer feedback analyser")
st.write("Enter a customer review to predict whether its sentiment is positive or negative.")

review = st.text_area("Customer review", placeholder="Type a customer review here...")

if st.button("Analyse"):
    if not review.strip():
        st.warning("Please enter a customer review first.")
    else:
        sentiment_analyser, model_error = load_sentiment_analyser()
        if model_error is not None:
            st.error(f"Could not load the sentiment model: {model_error}")
        else:
            try:
                result = sentiment_analyser(review.strip(), truncation=True)[0]
            except (OSError, RuntimeError) as error:
                st.error(f"Could not analyse the review: {error}")
            else:
                st.subheader("Analysis")
                st.write(f"Sentiment: **{result['label'].capitalize()}**")
                st.metric("Confidence score", f"{result['score']:.1%}")

st.divider()
st.subheader("Analyse reviews from a CSV")
st.write("Upload a CSV file with a column named `review`.")

csv_file = st.file_uploader("Choose a CSV file", type=["csv"])

if csv_file is not None:
    if not csv_file.name.lower().endswith(".csv"):
        st.error("Please upload a CSV file.")
    else:
        try:
            reviews_df = pd.read_csv(csv_file)
        except (pd.errors.EmptyDataError, pd.errors.ParserError, UnicodeDecodeError) as error:
            st.error(f"Could not read the CSV file: {error}")
        else:
            if "review" not in reviews_df.columns:
                st.error("The CSV must contain a column named 'review'.")
            else:
                review_texts = reviews_df["review"].astype("string").str.strip()
                non_empty_reviews = review_texts.notna() & review_texts.ne("")
                results_df = reviews_df.loc[non_empty_reviews].copy()
                review_texts = review_texts.loc[non_empty_reviews].tolist()

                if results_df.empty:
                    st.warning("The CSV does not contain any non-empty reviews.")
                else:
                    sentiment_analyser, model_error = load_sentiment_analyser()
                    if model_error is not None:
                        st.error(f"Could not load the sentiment model: {model_error}")
                    else:
                        try:
                            predictions = sentiment_analyser(review_texts, truncation=True)
                        except (OSError, RuntimeError) as error:
                            st.error(f"Could not analyse the reviews: {error}")
                        else:
                            results_df["sentiment"] = [
                                prediction["label"].capitalize()
                                for prediction in predictions
                            ]
                            results_df["confidence"] = [
                                prediction["score"] for prediction in predictions
                            ]

                            total_count = len(results_df)
                            positive_count = (results_df["sentiment"] == "Positive").sum()
                            negative_count = (results_df["sentiment"] == "Negative").sum()

                            total_column, positive_column, negative_column = st.columns(3)
                            total_column.metric("Total reviews", total_count)
                            positive_column.metric("Positive reviews", positive_count)
                            negative_column.metric("Negative reviews", negative_count)
                            st.dataframe(results_df, hide_index=True)