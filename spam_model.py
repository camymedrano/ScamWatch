import pandas as pd
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

# Load and clean the dataset
folder = Path(__file__).parent

data = pd.read_csv(
    folder / "sms_spam.tsv",
    sep="\t",
    names=["label", "message"]
)

data = data.dropna()
data = data.drop_duplicates(subset="message")

# Separate messages and labels
X = data["message"]
y = data["label"]

# Split into 80% training and 20% testing
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Create and train the machine learning model
model = Pipeline([
    ("vectorizer", TfidfVectorizer()),
    ("classifier", MultinomialNB())
])

model.fit(X_train, y_train)

# Evaluate the model on unseen messages
predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)
precision = precision_score(y_test, predictions, pos_label="spam")
recall = recall_score(y_test, predictions, pos_label="spam")
f1 = f1_score(y_test, predictions, pos_label="spam")

# Predict whether a new message is spam
def predict_message(message):
    prediction = model.predict([message])[0]
    probabilities = model.predict_proba([message])[0]

    spam_index = list(model.classes_).index("spam")
    spam_probability = probabilities[spam_index]

    return prediction, spam_probability
