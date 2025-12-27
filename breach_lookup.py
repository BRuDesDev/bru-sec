import requests
from bs4 import BeautifulSoup
import time


def scrape_leaked_email(email_addr):
    """
    Scrapes a public breach database for an email.

    Parameters:
        email (str): The email address to search.

    Returns:
        list: A list of breaches found or an error message.
    """
    url = f"https://leakeddata.com/search?q={email_addr}"
    headers = {"User-Agent": "Mozilla/5.0"}

    max_retries = 3  # Limit retries to prevent infinite loops
    delay = 5  # Seconds between retries

    for attempt in range(max_retries):
        try:
            response = requests.get(url, headers=headers, timeout=10)

            # If the request succeeds, process the response
            if response.status_code == 200:
                soup = BeautifulSoup(response.text, "html.parser")
                results = []

                for div in soup.find_all("div", class_="breach-result"):
                    title = div.find("h2").text.strip()
                    link = div.find("a")["href"]
                    results.append({"title": title, "link": link})

                return results if results else "✅ No breaches found."

            elif response.status_code == 403:
                return "❌ Access denied. Try using a proxy or VPN."

        except requests.exceptions.ConnectTimeout:
            print(f"⚠️ Connection timed out. Retrying in {delay} seconds... ({attempt+1}/{max_retries})")
            time.sleep(delay)

        except requests.exceptions.RequestException as e:
            return f"❌ Error: {str(e)}"

    return "❌ Failed to retrieve data after multiple attempts."


# Example Usage:
if __name__ == "__main__":
    email = "jahshuabru@gmail.com"
    breaches = scrape_leaked_email(email)

    print("\n🔍 Leaked Email Data:")
    if isinstance(breaches, list):
        for breach in breaches:
            print(f"🔹 {breach['title']}\n   ↳ {breach['link']}\n")
    else:
        print(breaches)
