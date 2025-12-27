from google_search import google_dork


def search_leaked_email(email):
    """
    Uses Google Dorking to check if an email has been leaked in data dumps.

    Parameters:
        email (str): The email address to search.

    Returns:
        list or str: A list of potential leak sources or an error message.
    """
    queries = [
        f'site:pastebin.com "{email}"',
        f'site:throwbin.io "{email}"',
        f'site:breachforums.com "{email}"',
        f'site:github.com "{email}"',
        f'"{email}" filetype:txt',
        f'"{email}" filetype:csv',
    ]

    results = []

    for query in queries:
        search_results = google_dork(query)

        # Ensure search_results is a list before extending
        if isinstance(search_results, list) and search_results:
            results.extend(search_results)

    return results if results else "✅ No leaked data found."


# Example Usage:
if __name__ == "__main__":
    email = "brutopiadev@gmail.com"
    leaks = search_leaked_email(email)

    print("\n🔍 Leaked Email Data Sources:")

    # Check if we got a list or an error string
    if isinstance(leaks, list):
        for leak in leaks:
            if isinstance(leak, dict) and 'title' in leak and 'link' in leak:
                print(f"🔹 {leak['title']}\n   ↳ {leak['link']}\n")
            else:
                print(f"⚠️ Unexpected data format: {leak}")
    else:
        print(leaks)  # Print the error message
