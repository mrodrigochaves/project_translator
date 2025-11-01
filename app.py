
"""
App v0.1 - URL reader module
Author: Márcio Rodrigo

Purpose: Execute the project.
"""
import sys
from read_url import extract_text_from_url
from translator import translate_article


def main():
    if len(sys.argv) < 2:
        print("Usage: python app.py <url> [lang]")
        raise SystemExit(1)
    url = sys.argv[1]
    lang = sys.argv[2] if len(sys.argv) > 2 else "português"
    text = extract_text_from_url(url)
    if not text:
        print("Failed to extract text from URL")
        raise SystemExit(2)
    translated = translate_article(text, lang)
    print(translated)


if __name__ == "__main__":
    main()
