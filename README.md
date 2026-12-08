# Customer Feedback Analyser 📊

## Project Overview
Customer Feedback Analyser is a Python-based web application that analyses customer reviews using sentiment analysis. It helps users understand customer opinions and provides a purchase recommendation based on the overall sentiment of the reviews.

## Features
- Upload customer reviews through a CSV file.
- Paste customer reviews directly into the application.
- Automatically detect the likely review-text column in uploaded CSV files.
- Classify reviews into Positive, Negative, and Neutral categories.
- Visualise sentiment distribution using a pie chart.
- Generate purchase recommendations based on customer feedback.

## Technologies Used
- Python
- Streamlit
- NLTK
- VADER Sentiment Analysis
- Matplotlib
- CSV

## How It Works
1. Upload a CSV file containing customer reviews or paste reviews directly.
2. Select the column containing review text when uploading a CSV.
3. The application analyses each review using VADER sentiment analysis.
4. Reviews are classified as Positive, Negative, or Neutral.
5. A pie chart displays the sentiment distribution.
6. The application generates a purchase recommendation based on the sentiment percentages.

## Purchase Recommendation Logic
- **BUY:** Positive reviews are at least 65% and negative reviews are below 20%.
- **CONSIDER CAREFULLY:** Positive reviews are at least 50%, but the BUY condition is not met.
- **DO NOT BUY:** Positive reviews are below 50%.

## Installation and Setup

Install the required libraries:

```bash
pip install streamlit nltk matplotlib
```

## Run the Application

```bash
streamlit run feedback_analyser.py
```

The application will open in your web browser.

## Project Demo
Demo video link will be added here.

## AI Assistance
AI tools were used to assist with code generation and development. The project is being used as a learning exercise to understand Python, web applications, and sentiment analysis.

## Learning Outcomes
- Understanding Python application development.
- Working with CSV files.
- Learning sentiment analysis using NLTK and VADER.
- Creating interactive web applications using Streamlit.
- Visualising data using Matplotlib.
- Applying sentiment analysis to customer feedback.
