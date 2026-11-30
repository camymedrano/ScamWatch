# ScamWatch

## Project Overview

ScamWatch is an interactive app that helps people understand common scams, financial losses, and ways to stay safe. Our main target users are college students and older adults.

## Live App

https://scamwatch-dashboard.streamlit.app/

## Features

- Home page with important fraud statistics.
- Interactive fraud trends from 2001 to 2024.
- Comparison of scam categories and financial losses.
- Historical scam category comparisons from 2022 to 2024.
- Financial loss comparisons between age groups.
- Scam prevention and safety tips.
- Scam Checker that identifies common warning signs.
- Interactive scam awareness quiz with automatic scoring.
- Links to FTC resources and the Reddit scam community.

## Data Source

We used data from the FTC Consumer Sentinel Network Data Book 2024.

We downloaded the original FTC CSV datasets and compared them with our prepared datasets to verify the accuracy of our age-group statistics, yearly fraud reports, and historical scam category comparisons. The original FTC files are also included in our GitHub repository.

https://www.ftc.gov/reports/consumer-sentinel-network-data-book-2024

Our CSV files were created using data from the FTC report.

## Tools Used

- Google Colab: Data analysis and graphs.
- Python: Programming and calculations.
- Pandas: Reading and organizing data.
- Matplotlib: Creating graphs in Colab.
- Plotly: Creating interactive graphs.
- GitHub: Storing our project files.
- Streamlit: Building and publishing our app.

## Data Limitations

The FTC data is based on consumer reports that are not independently verified. Many scams may also go unreported. Age information was available for only 45% of fraud reports in 2024. Changes in reporting habits and category definitions may affect comparisons over time.

The Scam Checker uses keywords to identify possible warning signs. It cannot guarantee whether something is a scam.

## How to Run the App

Install the required libraries:

`pip install -r requirements.txt`

Run the application:

`streamlit run app.py`

## Team Members

- **Alejandro:** App content and information accuracy.
- **Camila:** Visual design and user experience.
- **Samina:** App functionality.

All three members help test the app, review the results, and prepare the presentation.

## AI Disclosure

We used ChatGPT to help us understand Python, organize data, write and improve code, troubleshoot errors, and develop the app's features. AI also helped us prepare CSV files from the FTC report.
## App Screenshots

### Home Page
![Home Page](home.png)

### Fraud Trends
![Fraud Trends](fraud-trends.png)

### Scam Categories
![Scam Categories](scam-categories.png)

### Age Groups
![Age Groups](age-groups.png)

### Scam Checker
![Scam Checker](scam-checker.png)

### Interactive Quiz
![Interactive Quiz](quiz.png)
## SQLite Database

ScamWatch uses SQLite to store user feedback.

The database stores ratings, helpfulness responses,
suggestions, and submission timestamps.

SQL INSERT queries save feedback, while SELECT,
COUNT, and AVG queries calculate community statistics.

Feedback is voluntary and requires user consent.
Local database storage may reset when the app redeploys.
## Machine Learning Spam Detector

ScamWatch includes a trained binary classification model
that predicts whether a text message is spam or non-spam.

- Algorithm: Multinomial Naive Bayes
- Feature extraction: TF-IDF
- Library: Scikit-learn
- Training data: 80%
- Held-out testing data: 20%
- Evaluation: Accuracy, Precision, Recall, and F1 Score

Duplicate messages are removed before splitting the dataset.

Dataset: [UCI SMS Spam Collection](https://archive.ics.uci.edu/dataset/228/sms+spam+collection)

Model performance is displayed directly in the application.

Limitations: Spam classification does not guarantee that
a message is safe or determine whether it is confirmed fraud.
## Live Fraud Reports

ScamWatch retrieves recent fraud-related consumer complaints
from the Consumer Financial Protection Bureau (CFPB) API.

- Automatically scheduled daily updates using GitHub Actions.
- Displays the latest API update timestamp.
- Retrieves 50 recent fraud-related complaints.
- Provides an interactive table and bar chart.
- Explains data limitations and identifies the source.

### Live Data Screenshots

![Live Fraud Reports](live-data.png)

![Live Data Chart](live-data-chart.png)
## Live Backend API

ScamWatch uses a separately hosted FastAPI backend
on Render for machine learning predictions.

- API: https://scamwatch-api-gh5u.onrender.com
- Documentation: https://scamwatch-api-gh5u.onrender.com/docs
- GET /metrics: Model performance
- POST /predict: Spam classification

The Streamlit frontend sends HTTP requests to the
backend and displays the returned predictions.

### Backend Verification

![Successful backend requests](backend-logs.png)

The server logs demonstrate successful HTTP 200
responses from prediction requests.

The free hosting service may experience delays
after periods of inactivity.
