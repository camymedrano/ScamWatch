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
from fastapi.responses import Response
from pathlib import Path
import json
import xml.etree.ElementTree as ET

@app.get("/rss")
def rss_feed():
    folder = Path(__file__).parent

    with open(folder / "live_complaints.json") as file:
        data = json.load(file)

    rss = ET.Element("rss", version="2.0")
    channel = ET.SubElement(rss, "channel")

    ET.SubElement(channel, "title").text = "ScamWatch Fraud Updates"
    ET.SubElement(channel, "link").text = "https://scamwatch-dashboard.streamlit.app/"
    ET.SubElement(channel, "description").text = "Recent fraud-related consumer complaints from CFPB."

    item = ET.SubElement(channel, "item")
    ET.SubElement(item, "title").text = "Latest CFPB Complaint Update"
    ET.SubElement(item, "description").text = json.dumps(data)
    ET.SubElement(item, "link").text = "https://scamwatch-dashboard.streamlit.app/"
    ET.SubElement(item, "guid", isPermaLink="false").text = str(data.get("last_updated", "")) or json.dumps(data)

    return Response(
        content=ET.tostring(rss, encoding="utf-8"),
        media_type="application/rss+xml"
    )
