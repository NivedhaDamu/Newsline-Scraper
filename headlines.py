import sys
import requests
from bs4 import BeautifulSoup

URL = "https://www.bbc.com/news"
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/124.0.0.0 Safari/537.36"
    )
}
TARGET_COUNT = 5


def fetch_top_headlines(url: str, count: int = TARGET_COUNT) -> list[str]:
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
    except requests.RequestException as err:
        print(f"Error fetching {url}: {err}")
        sys.exit(1)

    # Check HTTP status code before parsing
    if response.status_code != 200:
        print(f"Failed to retrieve page. Status code: {response.status_code}")
        sys.exit(1)

    soup = BeautifulSoup(response.text, "html.parser")

    # BBC News headlines are placed in <h2 data-testid="card-headline"> tags
    items = soup.find_all("h2", attrs={"data-testid": "card-headline"})

    headlines = []
    seen = set()

    for item in items:
        text = item.get_text(strip=True)
        if text and text not in seen:
            seen.add(text)
            headlines.append(text)
        if len(headlines) == count:
            break

    return headlines


def main() -> None:
    headlines = fetch_top_headlines(URL, TARGET_COUNT)

    if not headlines:
        print("No headlines found. Inspect the page to verify the HTML tag or check if JavaScript rendering is required.")
        return

    for i, headline in enumerate(headlines, start=1):
        print(f"{i}. {headline}")

    if len(headlines) < TARGET_COUNT:
        print(f"\nNote: Found only {len(headlines)} headline(s) instead of {TARGET_COUNT}.")


if __name__ == "__main__":
    main()