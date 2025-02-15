import requests
from bs4 import BeautifulSoup


def fetch_website_content(url: str) -> str:
    """
    Fetch and extract text content from a website URL.
    Returns plain text or an error message string.
    """
    try:
        headers = {
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/120.0 Safari/537.36"
            )
        }
        response = requests.get(url, headers=headers, timeout=10)

        if response.status_code != 200:
            return f"Error: Failed to fetch URL (status code {response.status_code})"

        soup = BeautifulSoup(response.text, "html.parser")

        # Remove script and style elements
        for tag in soup(["script", "style", "noscript"]):
            tag.decompose()

        text = soup.get_text(separator=" ", strip=True)

        if not text:
            return "Error: No readable text found on this page."

        return text

    except requests.exceptions.RequestException as e:
        return f"Error: Failed to fetch URL ({e})"