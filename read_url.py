"""
App v0.1 - URL reader module
Author: Márcio Rodrigo

Purpose: Extract and clean visible text from a web page.
"""

import requests
from bs4 import BeautifulSoup
import re

def extract_text_from_url(url):
    """Fetch URL and return cleaned plain text."""
    # Trim trailing/leading spaces
    url = url.strip()

    response = requests.get(url)
    if response.status_code == 200:
        soup = BeautifulSoup(response.text, 'html.parser')

        # Remove script and style nodes
        for script_or_style in soup(["script", "style"]):
            script_or_style.decompose()

        # Extract visible text with space separator
        text = soup.get_text(separator=' ')

        # Normalize whitespace to a single space
        text = re.sub(r'\s+', ' ', text)

        # Optional: strip punctuation, keep alphanumerics and spaces only
        text = re.sub(r'[^a-zA-Z0-9\s]', '', text)

        # Final trim
        text = text.strip()

        return text
    else:
        print(f"Failed to fetch the URL. Status code: {response.status_code}")
        return None

if __name__ == "__main__":
    # Teste
    clean_text = extract_text_from_url('https://learn.microsoft.com/en-us/azure/virtual-machines/workloads/oracle/oracle-oci-overview  ')
    if clean_text:
        print(clean_text[:500] + "..." if len(clean_text) > 500 else clean_text)