from scraper import fetch_website_content
from model_interface import query_model
from utils import truncate_text, is_error_message


def main():
    print("🔗 Enter a website URL to scrape:")
    url = input("> ")

    print("\n⏳ Scraping website...")
    site_text = fetch_website_content(url)

    if is_error_message(site_text):
        print(site_text)
        return

    print("\n✅ Website content loaded. Start chatting!\n(Type 'exit' to quit)\n")

    while True:
        user_input = input("🧑 You: ").strip()

        if not user_input:
            continue

        if user_input.lower() in ["exit", "quit"]:
            print("👋 Goodbye!")
            break

        prompt = (
            "Using the information below, answer the user's question briefly in 1-2 lines.\n\n"
            f"Website Content:\n{truncate_text(site_text, 1500)}\n\n"
            f"User Question: {user_input}\n"
            "Answer:"
        )

        response = query_model(prompt)
        print(f"🤖 Bot: {response.strip()}\n")


if __name__ == "__main__":
    main()
