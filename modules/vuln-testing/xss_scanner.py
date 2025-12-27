import requests
from bs4 import BeautifulSoup
import urllib.parse

# XSS Payloads (Simple)
XSS_PAYLOADS = [
    "<script>alert('XSS')</script>",
    "'\"><script>alert('XSS')</script>",
    "<img src=x onerror=alert('XSS')>"
]


def scan_url_for_xss(target_url):
    """Scan a URL for possible XSS vulnerabilities."""
    print(f"Scanning {target_url} for XSS vulnerabilities...\n")

    # Parse the target URL
    parsed_url = urllib.parse.urlparse(target_url)
    query_params = urllib.parse.parse_qs(parsed_url.query)

    # Test XSS on GET parameters
    for param in query_params:
        for payload in XSS_PAYLOADS:
            xss_test_url = target_url.replace(param + "=" + query_params[param][0],
                                              param + "=" + urllib.parse.quote(payload))
            response = requests.get(xss_test_url)
            if payload in response.text:
                print(f"✅ Possible XSS vulnerability found in parameter '{param}' with payload: {payload}")

    # Check for forms (POST-based XSS)
    response = requests.get(target_url)
    soup = BeautifulSoup(response.text, 'html.parser')
    forms = soup.find_all("form")

    for form in forms:
        action = form.get("action")
        full_url = urllib.parse.urljoin(target_url, action) if action else target_url
        inputs = form.find_all("input")
        data = {}
        for input_tag in inputs:
            input_name = input_tag.get("name")
            if input_name:
                data[input_name] = XSS_PAYLOADS[0]  # Inject first payload

        post_response = requests.post(full_url, data=data)
        if XSS_PAYLOADS[0] in post_response.text:
            print(f"✅ Possible XSS vulnerability found in form at {full_url}")

    print("\nScan completed.")


# Example usage:
target = input("Enter the URL to scan: ")
scan_url_for_xss(target)
