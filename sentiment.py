import requests
from config import HF_API_KEY

api_url = "https://api-inference.huggingface.co/models/distilbert-base-uncased-finetuned-sst-2-english"

headers = {
    "Authorization": f"Bearer {HF_API_KEY}",
}

sample_text = "WHY DO NONE OF THE HUGGING FACE LINKS WORK?"

response = requests.post(api_url, headers=headers, json={"inputs": sample_text})

if response.status_code == 200:
    result = response.json()
    print(f"SENTIMENT ANALYSIS RESULT: {result[0]['label']}, CONFIDENCE SCORE: {result[0]['score']}")
else:
    print(f"Error: {response.status_code}")