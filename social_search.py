from google_search import google_dork


def search_social_media(name):
    """
    Uses Google Dorking to find social media profiles for a person.

    Parameters:
        name (str): The person's name to search.

    Returns:
        dict: A dictionary containing social media links.
    """
    queries = {
        "LinkedIn": f'site:linkedin.com/in/ "{name}"',
        "Twitter": f'site:twitter.com "{name}"',
        "Facebook": f'site:facebook.com/public "{name}"',
        "Instagram": f'site:instagram.com "{name}"'
    }

    results = {}

    for platform, query in queries.items():
        search_results = google_dork(query)
        if isinstance(search_results, list) and search_results:
            results[platform] = search_results[0]["link"]  # Get first result

    return results


# Example Usage:
if __name__ == "__main__":
    name = "Josh Bruton"
    social_profiles = search_social_media(name)
    print("\n🔍 Social Media Profiles:")
    for platform, link in social_profiles.items():
        print(f"{platform}: {link}")

#
# site:linkedin.com/in/
# site:facebook.com
# site:twitter.com
# site:instagram.com
# site:pinterest.com
# site:github.com
# "email" "@gmail.com"