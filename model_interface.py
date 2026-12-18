import os

from dotenv import load_dotenv
import requests


HF_API_URL = "https://api-inference.huggingface.co/models/HuggingFaceH4/zephyr-7b-beta"


def query_model(prompt: str, api_key: str | None = None, timeout: int = 60) -> str:
    """Send a prompt to the Zephyr-7B model and return its generated response text."""
    load_dotenv()
    token = (api_key or os.getenv("HF_API_KEY") or "").strip()
    if not token:
        return "Error: HF_API_KEY environment variable is not set."

    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
    }

    payload = {
        "inputs": prompt,
        "parameters": {
            "max_new_tokens": 128,
            "temperature": 0.3,
            "return_full_text": False,
        },
    }

    try:
        response = requests.post(HF_API_URL, headers=headers, json=payload, timeout=timeout)
        response.raise_for_status()
        data = response.json()

        if isinstance(data, dict) and "error" in data:
            return f"Error: Hugging Face API returned: {data['error']}"

        if isinstance(data, list) and data and isinstance(data[0], dict):
            if "generated_text" in data[0]:
                return str(data[0]["generated_text"]).strip()

        return str(data)

    except (requests.exceptions.RequestException, ValueError) as exc:
        return f"Error: Failed to call Hugging Face API ({exc})"
