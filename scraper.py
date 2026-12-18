from urllib.parse import urlparse

from bs4 import BeautifulSoup
import requests


def normalize_url(url: str) -> str:
    """Validate and normalize a user-supplied HTTP/HTTPS URL."""
    cleaned = (url or "").strip()
    if not cleaned:
        raise ValueError("Please enter a valid URL.")

    if "://" not in cleaned:
        cleaned = f"https://{cleaned}"

    parsed = urlparse(cleaned)
    if parsed.scheme not in {"http", "https"} or not parsed.netloc:
        raise ValueError("Only valid http:// or https:// URLs are supported.")
    return cleaned


def fetch_website_content(url: str, timeout: int = 10) -> str:
    """Fetch and extract plain text from an HTML web page."""
    try:
        target_url = normalize_url(url)
    except ValueError as exc:
        return f"Error: {exc}"

    try:
        headers = {
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/120.0 Safari/537.36"
            )
        }
        response = requests.get(target_url, headers=headers, timeout=timeout)

        if response.status_code != 200:
            return f"Error: Failed to fetch URL (status code {response.status_code})"

        content_type = (response.headers.get("Content-Type") or "").lower()
        if content_type and not any(t in content_type for t in ("text/html", "text/plain", "xhtml")):
            return f"Error: Unsupported content type ({content_type})."

        soup = BeautifulSoup(response.text, "html.parser")
        for tag in soup(["script", "style", "noscript"]):
            tag.decompose()

        text = soup.get_text(separator=" ", strip=True)
        if not text:
            return "Error: No readable text found on this page."
        return text

    except requests.exceptions.RequestException as exc:
        return f"Error: Failed to fetch URL ({exc})"
