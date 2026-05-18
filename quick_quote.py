#!/usr/bin/env python3
"""quick-quote-cli – fetch and display a random inspirational quote.

Runs with a single command:
    python3 quick_quote.py
"""

import sys
import json
import urllib.request

API_URL = "https://api.quotable.io/random"

def fetch_quote():
    try:
        with urllib.request.urlopen(API_URL) as response:
            if response.status != 200:
                raise RuntimeError(f"Unexpected HTTP status: {response.status}")
            data = json.load(response)
            return data.get("content", ""), data.get("author", "Unknown")
    except Exception as e:
        sys.stderr.write(f"Error fetching quote: {e}\n")
        sys.exit(1)

def main():
    quote, author = fetch_quote()
    print(f"\n{quote}\n— {author}\n")

if __name__ == "__main__":
    main()
