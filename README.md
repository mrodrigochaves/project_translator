# Project Translator

A small CLI utility that reads a web page, extracts its visible text, and translates it using Azure OpenAI.

## Features
- **URL text extraction**
- **Cleaning and normalization** of the extracted text
- **Translation** via Azure OpenAI Responses API
- **Simple CLI**: `python app.py <url> [lang]`

## Requirements
- Python 3.10+
- Dependencies from `requirements.txt`
- Azure OpenAI credentials in `.env`

## Setup
1. Create and fill a `.env` file with your Azure OpenAI settings:
   ```env
   AZURE_OPENAI_ENDPOINT=your-endpoint
   AZURE_OPENAI_API_KEY=your-key
   AZURE_OPENAI_DEPLOYMENT=your-deployment-name
   # Optional (defaults to 2025-04-16)
   AZURE_OPENAI_API_VERSION=2025-04-16
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage
Run the CLI to scrape and translate a page:
```bash
python app.py <url> [lang]
```
- `url`: Web page to fetch
- `lang` (optional): Target language description. Defaults to `português`. Examples: `Portuguese`, `English`, `Spanish`.

Example:
```bash
python app.py https://learn.microsoft.com/en-us/azure/virtual-machines/ "Portuguese"
```

## Main Modules & Functions
- **`read_url.extract_text_from_url(url: str) -> str | None`**
  - Fetches the given URL and returns cleaned plain text.
  - Steps: trims URL, downloads HTML, removes `<script>`/`<style>`, extracts visible text with spaces, normalizes whitespace, removes punctuation, and trims.

- **`translator.translate_article(text: str, lang: str) -> str`**
  - Translates the provided text into the target language using Azure OpenAI Responses API.
  - Requires `.env` variables (`AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_DEPLOYMENT`).
  - Returns translation as markdown.

- **`app.main()`**
  - CLI entry point. Reads arguments, extracts URL text, translates to the requested language, and prints the result.

## Notes
- Make sure the URL is publicly accessible.
- The translation quality depends on your Azure OpenAI deployment.
- Punctuation stripping in extraction is intentional to keep the text simple for translation; adjust in `read_url.py` if needed.
