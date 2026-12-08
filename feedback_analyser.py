import csv
import io
import nltk
import streamlit as st
import matplotlib.pyplot as plt
from nltk.sentiment.vader import SentimentIntensityAnalyzer

# Download required NLTK data
nltk.download("vader_lexicon", quiet=True)

# Application title
st.title("Customer Feedback Analyzer")
st.write(
    "Upload a CSV file or paste customer reviews "
    "to generate a sentiment breakdown and purchase recommendation."
)

# 1. Choose input method
input_method = st.radio(
    "Choose how to provide reviews:",
    ["Upload CSV", "Paste Reviews"]
)

reviews = []

# 2. CSV Upload Option
if input_method == "Upload CSV":

    uploaded_file = st.file_uploader(
        "Upload your reviews CSV file",
        type=["csv"]
    )

    if uploaded_file is not None:

        # Read uploaded file as text
        string_data = uploaded_file.getvalue().decode(
            "utf-8", errors="ignore"
        )

        reader = csv.DictReader(io.StringIO(string_data))
        rows = list(reader)

        if not rows or not reader.fieldnames:
            st.error("The uploaded CSV file is empty or invalid.")
            st.stop()

        # Detect likely review column
        default_col = next(
            (
                col for col in reader.fieldnames
                if any(
                    k in col.lower()
                    for k in ["review", "text", "comment", "feedback", "body"]
                )
            ),
            reader.fieldnames[0]
        )

        default_index = reader.fieldnames.index(default_col)

        # Let user select review column
        text_col = st.selectbox(
            "Select the column containing review text:",
            reader.fieldnames,
            index=default_index
        )

        # Extract non-empty reviews
        reviews = [
            row[text_col].strip()
            for row in rows
            if row.get(text_col) and row.get(text_col).strip()
        ]

# 3. Paste Reviews Option
else:

    review_text = st.text_area(
        "Paste your customer reviews (one review per line):",
        height=200,
        placeholder=(
            "Example:\n"
            "This product is amazing!\n"
            "Poor quality. Not worth the money.\n"
            "It's okay, nothing special."
        )
    )

    # Convert pasted text into a list of reviews
    reviews = [
        line.strip()
        for line in review_text.splitlines()
        if line.strip()
    ]

# 4. Check whether reviews are available
if not reviews:
    st.info("Please provide some valid customer reviews.")
    st.stop()

# 5. Analyze Sentiment
sia = SentimentIntensityAnalyzer()

sentiments = {
    "Positive": 0,
    "Negative": 0,
    "Neutral": 0
}

for review in reviews:

    score = sia.polarity_scores(review)["compound"]

    if score >= 0.05:
        sentiments["Positive"] += 1

    elif score <= -0.05:
        sentiments["Negative"] += 1

    else:
        sentiments["Neutral"] += 1

# 6. Plot the Pie Chart
st.subheader("Sentiment Breakdown")

labels = list(sentiments.keys())
sizes = list(sentiments.values())

colors = ["#4CAF50", "#F44336", "#FFC107"]

fig, ax = plt.subplots()

ax.pie(
    sizes,
    labels=labels,
    autopct="%1.1f%%",
    startangle=140,
    colors=colors
)

ax.axis("equal")

st.pyplot(fig)

# 7. Purchase Recommendation
st.subheader("Purchase Recommendation")

total = len(reviews)

pos_pct = (sentiments["Positive"] / total) * 100
neg_pct = (sentiments["Negative"] / total) * 100
neu_pct = (sentiments["Neutral"] / total) * 100

st.write(f"**Total Reviews Analyzed:** {total}")

st.write(
    f"Positive: {pos_pct:.1f}% | "
    f"Negative: {neg_pct:.1f}% | "
    f"Neutral: {neu_pct:.1f}%"
)

if pos_pct >= 65 and neg_pct < 20:

    st.success(
        "👍 **Recommendation: BUY** — "
        "The vast majority of customers had a positive experience."
    )

elif pos_pct >= 50:

    st.warning(
        "🤔 **Recommendation: CONSIDER CAREFULLY** — "
        "Mostly positive feedback, but check common complaints before buying."
    )

else:

    st.error(
        "👎 **Recommendation: DO NOT BUY** — "
        "High volume of negative or mixed customer reviews."
    )