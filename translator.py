"""
App v0.1 - Translator module
Author: Márcio Rodrigo

Purpose: Provide a simple function to translate arbitrary text using
Azure OpenAI (Responses API).
"""

import os
from dotenv import load_dotenv
from openai import AzureOpenAI

# Load .env then read Azure OpenAI configuration
load_dotenv()
AZURE_ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT")
AZURE_API_KEY = os.getenv("AZURE_OPENAI_API_KEY")
AZURE_API_VERSION = os.getenv("AZURE_OPENAI_API_VERSION", "2025-04-16")
AZURE_DEPLOYMENT = os.getenv("AZURE_OPENAI_DEPLOYMENT")

# Basic config validation
if not AZURE_ENDPOINT or not AZURE_API_KEY or not AZURE_DEPLOYMENT:
    raise RuntimeError(
        "Missing Azure OpenAI configuration. Set AZURE_OPENAI_ENDPOINT, AZURE_OPENAI_API_KEY, and AZURE_OPENAI_DEPLOYMENT."
    )

client = AzureOpenAI(
    azure_endpoint=AZURE_ENDPOINT,
    api_key=AZURE_API_KEY,
    api_version=AZURE_API_VERSION,
)

def translate_article(text: str, lang: str) -> str:
    """Translate given text to target language using Responses API.

    Args:
        text: Source text to translate.
        lang: Target language description (e.g., "Portuguese").

    Returns:
        Model output as markdown text.
    """
    prompt = (
        "You are a professional translator. "
        f"Translate the following text into {lang} and answer in markdown. Text: {text}"
    )
    resp = client.responses.create(
        model=AZURE_DEPLOYMENT,
        input=prompt,
    )
    content = getattr(resp, "output_text", None)
    if not content:
        # Fallback extraction within Responses payload structure
        content = resp.output[0].content[0].text  # type: ignore[index]
    return content

if __name__ == "__main__":
    sample_text = (
        "Microsoft and Oracle partnered to provide low latency, high throughput cross-cloud connectivity, "
        "allowing you to take advantage of the best of both clouds."
    )
    print(translate_article(sample_text, "Portuguese"))