import os
import requests

HF_API_URL = "https://api-inference.huggingface.co/models/HuggingFaceH4/zephyr-7b-beta"
HF_API_KEY = os.getenv("HF_API_KEY")


def query_model(prompt: str) -> str:
    """
    Send a prompt to the Zephyr-7B model and return its response text.
    """
    if not HF_API_KEY:
        return "Error: HF_API_KEY environment variable is not set."

    headers = {
        "Authorization": f"Bearer {HF_API_KEY}",
        "Content-Type": "application/json",
    }

    payload = {
        "inputs": prompt,
        "parameters": {
            "max_new_tokens": 128,
            "temperature": 0.3,
        },
    }

    try:
        response = requests.post(HF_API_URL, headers=headers, json=payload, timeout=60)
        response.raise_for_status()
        data = response.json()

        # Hugging Face text-generation usually returns a list with 'generated_text'
        if isinstance(data, list) and data and isinstance(data[0], dict):
            if "generated_text" in data[0]:
                return data[0]["generated_text"]

        return str(data)

    except requests.exceptions.RequestException as e:
        return f"Error: Failed to call Hugging Face API ({e})"
