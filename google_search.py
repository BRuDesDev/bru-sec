import json
import time
import random
from serpapi import GoogleSearch


def google_dork(query):
    """
    Performs a Google search using SerpAPI and returns structured results.

    Parameters:
        query (str): The Google search query (e.g., 'site:linkedin.com/in/ "John Doe"')

    Returns:
        list: A list of search results (title + link) or an error message.
    """
    api_key = "c0ad0533c7583f19eebf1b1bdc0bc1045fad2d8517bf6cb5a648533e49c47bd3"  # Replace with your real API key
    params = {
        "q": query,
        "api_key": api_key,
        "num": 10
    }

    try:
        # Add a small delay to prevent detection
        time.sleep(random.uniform(2, 5))
        search = GoogleSearch(params)
        results = search.get_dict()

        # Check for API errors
        if "error" in results:
            return f"⚠️ API Error: {results['error']}"

        # If no results
        if "organic_results" not in results or not results["organic_results"]:
            return "⚠️ No results found."

        # Extract structured results
        return [{"title": res["title"], "link": res["link"]} for res in results["organic_results"]]

    except Exception as e:
        return f"❌ Error: {str(e)}"


# Example Usage:
if __name__ == "__main__":
    query = 'site:facebook.com "Josh Bruton"'
    results = google_dork(query)

    # Handle error messages separately
    if isinstance(results, str):
        print(results)  # Print error message
    else:
        print("\n🔍 Search Results:")
        for res in results:
            print(f"🔹 {res['title']}\n   ↳ {res['link']}\n")

        # ✅ Save results to JSON file
        with open("search_results.json", "w") as f:
            json.dump(results, f, indent=4)

        print("\n✅ Results saved to search_results.json")

#
# site:linkedin.com/in/
# site:facebook.com
# site:twitter.com
# site:instagram.com
# site:pinterest.com
# site:github.com
# "email" "@gmail.com"
