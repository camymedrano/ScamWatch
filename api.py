from fastapi import FastAPI
from pydantic import BaseModel
from spam_model import predict_message, accuracy, precision, recall, f1

app = FastAPI(
    title="ScamWatch API",
    description="Fraud awareness and spam detection service",
    version="1.0.0"
)

# Define the message input
class MessageInput(BaseModel):
    message: str

# Check whether the API is running
@app.get("/")
def home():
    return {
        "service": "ScamWatch API",
        "status": "online"
    }

# Return machine learning performance
@app.get("/metrics")
def metrics():
    return {
        "accuracy": float(accuracy),
        "precision": float(precision),
        "recall": float(recall),
        "f1": float(f1)
    }

# Analyze a message using our trained model
@app.post("/predict")
def predict(data: MessageInput):
    prediction, probability = predict_message(data.message)

    return {
        "prediction": str(prediction),
        "spam_probability": float(probability),
        "disclaimer": "Spam detection does not guarantee message safety."
    }
