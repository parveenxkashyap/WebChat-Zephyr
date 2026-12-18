from types import SimpleNamespace
from unittest.mock import patch

import pytest

import model_interface
import scraper
from utils import is_error_message, truncate_text


def test_utils_helpers():
    assert truncate_text("", 10) == ""
    assert truncate_text("hello world", 5) == "hello"
    assert is_error_message("Error: something failed")
    assert not is_error_message("Normal output")


def test_normalize_url():
    assert scraper.normalize_url("example.com") == "https://example.com"
    assert scraper.normalize_url("http://example.com/a") == "http://example.com/a"
    with pytest.raises(ValueError):
        scraper.normalize_url("file:///etc/passwd")
    with pytest.raises(ValueError):
        scraper.normalize_url("   ")


def test_fetch_website_content_strips_scripts_and_checks_content_type():
    html_resp = SimpleNamespace(
        status_code=200,
        headers={"Content-Type": "text/html; charset=utf-8"},
        text="<html><head><style>body{}</style></head><body><h1>Hello</h1><script>bad()</script><p>World</p></body></html>",
    )
    with patch("scraper.requests.get", return_value=html_resp):
        text = scraper.fetch_website_content("https://example.com")
    assert "Hello" in text and "World" in text
    assert "bad()" not in text

    pdf_resp = SimpleNamespace(
        status_code=200,
        headers={"Content-Type": "application/pdf"},
        text="%PDF-1.4",
    )
    with patch("scraper.requests.get", return_value=pdf_resp):
        err = scraper.fetch_website_content("https://example.com/doc.pdf")
    assert is_error_message(err)


def test_query_model_validates_key_and_parses_response(monkeypatch):
    monkeypatch.delenv("HF_API_KEY", raising=False)
    with patch("model_interface.load_dotenv"):
        assert is_error_message(model_interface.query_model("Hi"))

    ok_resp = SimpleNamespace(
        raise_for_status=lambda: None,
        json=lambda: [{"generated_text": "  Paris is the capital.  "}],
    )
    with patch("model_interface.requests.post", return_value=ok_resp) as mock_post:
        res = model_interface.query_model("Capital of France?", api_key="hf_test_token")
    assert res == "Paris is the capital."
    assert mock_post.call_args.kwargs["json"]["parameters"]["return_full_text"] is False
