
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path
import sqlite3
import json
import requests
from spam_model import predict_message, accuracy, precision, recall, f1
# Set up the website
st.set_page_config(
    page_title="ScamWatch",
    page_icon="🛡️",
    layout="wide"
)

# Load our three FTC datasets
folder = Path(__file__).parent

# Create a database for anonymous user feedback
db_path = folder / "feedback.db"

with sqlite3.connect(db_path) as conn:
    conn.execute("""
        CREATE TABLE IF NOT EXISTS feedback (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            rating INTEGER NOT NULL,
            helpful TEXT NOT NULL,
            comments TEXT,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)


age = pd.read_csv(folder / "ftc_age_2024_transcribed.csv")
scams = pd.read_csv(folder / "ftc_scam_categories_2024_transcribed.csv")
trends = pd.read_csv(folder / "ftc_yearly_fraud_2001_2024_transcribed.csv")

# Create the navigation menu
st.sidebar.title("🛡️ ScamWatch")
st.sidebar.caption("Stay informed. Stay protected.")

page = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "Fraud Trends",
        "Scam Categories",
        "Age Groups",
        "Safety Tips",
        "Scam Checker",
        "Scam Quiz",
        "User Feedback",
        "Live Fraud Reports"
    ]
)


# HOME PAGE
if page == "Home":

    st.title("🛡️ Welcome to ScamWatch")
    st.subheader("Understand scams. Protect yourself.")

    st.write(
        "ScamWatch helps college students and older adults "
        "understand common scams, financial losses, "
        "and ways to stay safe."
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("2024 Fraud Reports", "2.6 Million")
    col2.metric("Reported Money Lost", "$12.5 Billion")
    col3.metric("Median Financial Loss", "$497")

    st.divider()

    st.subheader("What did we discover?")

    st.info(
        "Investment scams cause large financial losses, "
        "even though other scams are reported more often."
    )

    st.info(
        "Younger fraud filers report losing money more often, "
        "while older adults tend to lose larger amounts."
    )

    st.write(
        "Use the navigation menu to explore our data "
        "and learn how to protect yourself."
    )

    st.subheader("About Our Project")
    st.write("COMP 150 — Loyola University Chicago")
    st.write("Created by Alejandro, Camila, and Samina.")


# FRAUD TRENDS PAGE
elif page == "Fraud Trends":

    st.title("📈 Fraud Trends")

    st.write(
        "Explore how reported fraud has changed "
        "in the United States over time."
    )

    # Let users choose a range of years
    years = st.slider(
        "Select a year range",
        min_value=2001,
        max_value=2024,
        value=(2001, 2024)
    )

    filtered = trends[
        (trends["year"] >= years[0]) &
        (trends["year"] <= years[1])
    ]

    fig = px.line(
        filtered,
        x="year",
        y="fraud_reports",
        markers=True,
        title="Fraud Reports Over Time",
        labels={
            "year": "Year",
            "fraud_reports": "Number of Reports"
        }
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("What does this mean?")

    st.write(
        "Reported fraud has increased over the long term. "
        "However, changes in reporting habits can also "
        "affect these numbers."
    )

    if st.checkbox("Show the data"):
        st.dataframe(filtered, hide_index=True)


# SCAM CATEGORIES PAGE
elif page == "Scam Categories":

    st.title("📊 Scam Categories")

    st.write(
        "Compare common scams and see which ones "
        "cause the greatest financial losses."
    )

    # Let users choose what to compare
    options = {
        "Number of Reports": "reports",
        "Total Financial Loss ($ Millions)": "total_loss_millions",
        "Median Financial Loss ($)": "median_loss_usd"
    }

    choice = st.selectbox(
        "What would you like to compare?",
        list(options.keys())
    )

    column = options[choice]

    sorted_scams = scams.sort_values(column)

    fig = px.bar(
        sorted_scams,
        x=column,
        y="scam_category",
        orientation="h",
        title=choice + " by Scam Category",
        labels={
            column: choice,
            "scam_category": "Scam Category"
        },
        color=column,
        color_continuous_scale="Blues"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Key Finding")

    st.write(
        "Imposter scams had the most reports, "
        "but investment scams caused almost "
        "$5.7 billion in reported losses in 2024."
    )

    if st.checkbox("Show the data"):
        st.dataframe(scams, hide_index=True)


    st.divider()

    st.subheader("Which Scam Categories Are Increasing?")

    history = pd.read_csv(
        folder / "ftc_category_trends_2022_2024.csv"
    )

    history["Change (%)"] = (
        (history["2024"] - history["2022"])
        / history["2022"] * 100
    ).round(2)

    selected_category = st.selectbox(
        "Choose a category to explore",
        history["category"].tolist()
    )

    selected_history = history[
        history["category"] == selected_category
    ]

    chart_data = selected_history.melt(
        id_vars="category",
        value_vars=["2022", "2023", "2024"],
        var_name="Year",
        value_name="Reports"
    )

    fig = px.line(
        chart_data,
        x="Year",
        y="Reports",
        markers=True,
        title=selected_category
    )

    st.plotly_chart(fig, use_container_width=True)

    change = selected_history["Change (%)"].iloc[0]

    st.metric(
        "Change from 2022 to 2024",
        f"{change:+.2f}%"
    )

    st.dataframe(history, hide_index=True)

    st.caption(
        "Source: FTC Data Book 2024, page 85. "
        "Category totals may include non-fraud reports. "
        "Changes in reporting and classification "
        "may affect comparisons."
    )


# AGE GROUPS PAGE
elif page == "Age Groups":

    st.title("👥 Scams and Age Groups")

    st.write(
        "Explore how fraud affects younger "
        "and older adults differently."
    )

    selected_age = st.selectbox(
        "Choose an age group",
        age["age_group"].tolist()
    )

    selected = age[
        age["age_group"] == selected_age
    ].iloc[0]

    col1, col2 = st.columns(2)

    col1.metric(
        "Reports Involving Money Loss",
        f"{selected['percent_reporting_loss']}%"
    )

    col2.metric(
        "Median Financial Loss",
        f"${selected['median_loss_usd']:,.0f}"
    )

    fig1 = px.bar(
        age,
        x="age_group",
        y="percent_reporting_loss",
        title="Percentage Reporting Money Loss",
        labels={
            "age_group": "Age Group",
            "percent_reporting_loss": "Percentage (%)"
        },
        color_discrete_sequence=["orange"]
    )

    fig1.update_yaxes(range=[0, 100])

    fig2 = px.bar(
        age,
        x="age_group",
        y="median_loss_usd",
        title="Median Financial Loss by Age",
        labels={
            "age_group": "Age Group",
            "median_loss_usd": "Median Loss ($)"
        }
    )

    col1, col2 = st.columns(2)

    col1.plotly_chart(fig1, use_container_width=True)
    col2.plotly_chart(fig2, use_container_width=True)

    st.subheader("Key Finding")

    st.write(
        "Younger people who file fraud reports "
        "report losing money more often. "
        "However, older adults tend to lose "
        "larger amounts of money."
    )

    st.caption(
        "Age information was available for only "
        "45% of fraud reports in 2024."
    )


# SAFETY TIPS PAGE
elif page == "Safety Tips":

    st.title("🔒 How to Stay Safe")

    st.subheader("Tips for College Students")

    st.markdown("""
- Be careful with job offers that sound too good to be true.
- Never pay money to get a job.
- Check scholarship and student loan offers carefully.
- Avoid clicking suspicious links in emails or texts.
- Never share your passwords or verification codes.
    """)

    st.subheader("Tips for Older Adults")

    st.markdown("""
- Be careful with unexpected phone calls.
- Verify requests for money with family members.
- Never send gift cards to someone demanding payment.
- Be suspicious of guaranteed investment returns.
- Do not give strangers remote access to your computer.
    """)

    st.subheader("Useful Resources")

    st.link_button(
        "Report Fraud to the FTC",
        "https://reportfraud.ftc.gov/"
    )

    st.link_button(
        "FTC Consumer Advice",
        "https://consumer.ftc.gov/"
    )

    st.link_button(
        "Visit the Reddit Scam Community",
        "https://www.reddit.com/r/Scams/"
    )

    st.caption(
        "Reddit is a public community, not an official "
        "fraud reporting service. Never post private information."
    )


# SCAM CHECKER PAGE
elif page == "Scam Checker":

    st.title("💬 Scam Checker")

    st.write(
        "Describe a suspicious message or situation. "
        "Our tool will look for common scam warning signs."
    )

    st.warning(
        "Do not enter passwords, bank details, "
        "phone numbers, or other personal information."
    )

    message = st.text_area(
        "Describe the suspicious situation:",
        placeholder="Someone asked me to pay with gift cards..."
    )

    # Common scam warning signs
    warning_signs = {
        "gift card": "Requests for gift card payments.",
        "urgent": "Pressure to act quickly.",
        "password": "Requests for passwords.",
        "verification code": "Requests for security codes.",
        "guaranteed return": "Promises of guaranteed profits.",
        "wire transfer": "Requests for wire transfers.",
        "you won": "Unexpected prize announcements.",
        "crypto": "Requests involving cryptocurrency.",
        "pay upfront": "Requests for advance payments.",
        "remote access": "Requests to access your computer."
    }

    if st.button("Check for Warning Signs"):

        if not message.strip():
            st.warning("Please describe a situation first.")

        else:
            matches = []

            for keyword, explanation in warning_signs.items():
                if keyword in message.lower():
                    matches.append(explanation)

            if matches:
                st.warning("Potential scam warning signs found:")

                for match in matches:
                    st.write("• " + match)

                st.write(
                    "Avoid sending money or personal information "
                    "until you independently verify the request."
                )

            else:
                st.info(
                    "No listed warning signs were detected. "
                    "This does not mean the situation is safe."
                )

    st.caption(
        "This is a basic keyword-based educational tool, "
        "not an AI chatbot or a guaranteed scam detector."
    )

    st.link_button(
        "Ask the Reddit Scam Community",
        "https://www.reddit.com/r/Scams/"
    )


# SCAM QUIZ PAGE
elif page == "Scam Quiz":

    st.title("🧠 Scam Awareness Quiz")

    st.write(
        "Test your knowledge and see how well "
        "you can recognize common scams."
    )

    questions = [
        (
            "Someone claiming to be from the IRS asks "
            "you to pay with gift cards. What should you do?",
            ["Pay immediately",
             "Hang up and verify independently",
             "Share your bank information"],
            1
        ),
        (
            "A company offers you a job but asks "
            "you to pay a fee first. What should you do?",
            ["Pay the fee",
             "Send your credit card details",
             "Verify the company before proceeding"],
            2
        ),
        (
            "Someone promises guaranteed investment "
            "profits. Is this a warning sign?",
            ["Yes", "No", "Only for older adults"],
            0
        ),
        (
            "Someone asks for your verification code. "
            "What should you do?",
            ["Share the code",
             "Keep the code private",
             "Post it online"],
            1
        ),
        (
            "You receive an unexpected text with "
            "a suspicious link. What should you do?",
            ["Click the link",
             "Forward it to friends",
             "Avoid clicking and verify the sender"],
            2
        )
    ]

    answers = []

    # Display all quiz questions
    with st.form("scam_quiz"):

        for i, (question, options, correct) in enumerate(questions):

            answer = st.radio(
                f"{i + 1}. {question}",
                options,
                index=None,
                key=f"quiz_{i}"
            )

            answers.append(answer)

        submitted = st.form_submit_button("Submit Answers")

    # Calculate and display the score
    if submitted:

        if None in answers:
            st.warning("Please answer all questions.")

        else:
            score = 0

            for i, (question, options, correct) in enumerate(questions):

                if answers[i] == options[correct]:
                    score += 1
                    st.success(f"Question {i + 1}: Correct!")

                else:
                    st.error(
                        f"Question {i + 1}: Correct answer: "
                        f"{options[correct]}"
                    )

            st.metric("Your Score", f"{score}/5")
            st.progress(score / 5)

            if score == 5:
                st.balloons()
                st.success("Excellent! You know your scam warning signs.")

            elif score >= 3:
                st.info("Good job! Keep learning about scams.")

            else:
                st.warning("Visit our Safety Tips page to learn more.")

# Source and data limitations
st.divider()

st.caption(
    "Source: FTC Consumer Sentinel Network Data Book 2024."
)

st.markdown(
    "[View the original FTC report]"
    "(https://www.ftc.gov/reports/"
    "consumer-sentinel-network-data-book-2024)"
)

st.caption(
    "Data was transcribed from the FTC report. "
    "Consumer reports are not independently verified "
    "and do not represent every fraud incident."
)
if page == "User Feedback":
    st.title("User Feedback")
    st.write("Help us improve ScamWatch!")

    st.subheader("Privacy Notice")
    st.info(
        "Feedback is voluntary. We do not ask for your identity. "
        "Responses are stored in our project database for educational purposes. "
        "Anonymous feedback and summary statistics may be shared with our instructor "
        "and included in our class presentation. Please do not include "
        "names, emails, passwords, or personal information."
    )

    with st.form("feedback_form"):
        rating = st.slider("How would you rate ScamWatch?", 1, 5, 5)

        helpful = st.radio(
            "Was ScamWatch helpful?",
            ["Yes", "Somewhat", "No"]
        )

        comments = st.text_area("Suggestions for improvement")

        consent = st.checkbox(
            "I agree to have my feedback stored and shared anonymously for this class project."
        )

        submitted = st.form_submit_button("Submit Feedback")

        if submitted:
            if consent:
                with sqlite3.connect(db_path) as conn:
                    conn.execute(
                        "INSERT INTO feedback (rating, helpful, comments) VALUES (?, ?, ?)",
                        (rating, helpful, comments)
                    )

                st.success("Thank you for your feedback!")
            else:
                st.warning("Please provide consent before submitting.")

    st.divider()
    st.subheader("Community Feedback Statistics")

    with sqlite3.connect(db_path) as conn:
        total, average = conn.execute(
            "SELECT COUNT(*), AVG(rating) FROM feedback"
        ).fetchone()

        helpful_count = conn.execute(
            "SELECT COUNT(*) FROM feedback WHERE helpful = 'Yes'"
        ).fetchone()[0]

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Responses", total)

    col2.metric(
        "Average Rating",
        f"{average:.1f}/5" if average is not None else "N/A"
    )

    col3.metric(
        "Found Helpful",
        f"{helpful_count / total * 100:.0f}%" if total > 0 else "N/A"
    )


if page == "Scam Checker":
    st.divider()
    st.header("AI-Powered Spam Detector")

    st.write(
        "Our machine learning model analyzes messages "
        "and predicts whether they are spam or legitimate."
    )

    st.info("Do not enter passwords or personal information.")

    ai_message = st.text_area(
        "Enter a message to analyze:",
        key="ai_message"
    )

    if st.button("Analyze with AI"):
        if ai_message.strip():
            try:
                response = requests.post(
                    "https://scamwatch-api-gh5u.onrender.com/predict",
                    json={"message": ai_message},
                    timeout=90
                )
                response.raise_for_status()
                result = response.json()
                prediction = result["prediction"]
                probability = result["spam_probability"]
            except requests.RequestException:
                st.error("API unavailable. Please try again.")
                st.stop()

            if prediction == "spam":
                st.error("Warning: Potential spam detected!")
            else:
                st.success("Message classified as non-spam.")

            st.metric("Estimated Spam Probability", f"{probability:.1%}")
        else:
            st.warning("Please enter a message.")

    st.subheader("Machine Learning Model Performance")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Accuracy", f"{accuracy:.1%}")
    col2.metric("Precision", f"{precision:.1%}")
    col3.metric("Recall", f"{recall:.1%}")
    col4.metric("F1 Score", f"{f1:.1%}")

    st.caption(
        "Trained using the UCI SMS Spam Collection dataset. "
        "80% training data and 20% held-out testing data."
    )

    st.warning(
        "This model detects spam patterns, not confirmed fraud. "
        "A non-spam prediction does not guarantee safety."
    )
if page == "Live Fraud Reports":
    st.title("Live Fraud Reports")

    st.write(
        "Explore recent fraud-related consumer complaints "
        "from the Consumer Financial Protection Bureau."
    )

    live_file = folder / "live_complaints.json"

    if live_file.exists():
        with open(live_file, "r") as file:
            live_data = json.load(file)

        st.caption(
            f"Last API update (UTC): {live_data['last_updated']}"
        )

        complaints = pd.DataFrame(live_data["complaints"])

        st.metric("Complaints Retrieved", len(complaints))

        if not complaints.empty:
            st.subheader("Recent Consumer Complaints")

            st.dataframe(
                complaints,
                use_container_width=True,
                hide_index=True
            )

            st.subheader("Complaints by Product")

            product_counts = (
                complaints["product"]
                .value_counts()
                .reset_index()
            )

            product_counts.columns = ["Product", "Reports"]

            fig = px.bar(
                product_counts,
                x="Product",
                y="Reports",
                title="Recent Complaints by Product"
            )

            st.plotly_chart(fig, use_container_width=True)

        st.info(
            "Data is scheduled to update daily "
            "through GitHub Actions."
        )

    else:
        st.warning("Live data is not available yet.")

    st.caption(
        "Source: Consumer Financial Protection Bureau (CFPB)."
    )

    st.warning(
        "These are consumer-reported complaints, "
        "not independently verified fraud cases. "
        "This sample does not represent all fraud incidents."
    )
st.sidebar.markdown("---")
st.sidebar.link_button(
    "Subscribe to Fraud Updates (RSS)",
    "https://scamwatch-api-gh5u.onrender.com/rss"
)
