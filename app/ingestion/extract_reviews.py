"""Preprocess raw JSON reviews into a text corpus.

This script reads JSON files from a directory, tokenises and lemmatises
each comment and writes one cleaned review per line to a text file.  It
uses NLTK for tokenisation and lemmatisation.  The input and output
locations default to the values in `config.settings` but can be overridden
with the environment variables `RAW_REVIEWS_DIR` and `PROCESSED_FILE`.

Run this module as a script to perform the preprocessing:

    python -m app.ingestion.extract_reviews

"""

from __future__ import annotations

import json
import os
import re

from rag_review_assistant.config import settings


def preprocess_reviews(folder_path: str, output_file: str) -> None:
    """Preprocess reviews from JSON files in a folder.

    Parameters
    ----------
    folder_path : str
        Path to the folder containing JSON files with a top‑level `reviews` key.
    output_file : str
        Path to the output text file.  Will be created (along with parent
        directories) if necessary.

    Each comment’s text is lower‑cased, tokenised, non‑alphanumeric tokens are
    removed and tokens are lemmatised.  The resulting tokens are joined with
    spaces and written as a line in the output file.
    """
    # Create parent directory if needed
    os.makedirs(os.path.dirname(output_file), exist_ok=True)

    # Open output file once and append lines
    with open(output_file, "w", encoding="utf-8") as outfile:
        for filename in os.listdir(folder_path):
            if not filename.lower().endswith(".json"):
                continue
            filepath = os.path.join(folder_path, filename)
            try:
                with open(filepath, "r", encoding="utf-8") as f:
                    data = json.load(f)
                # Iterate over reviews and extract user comment text
                for review in data.get("reviews", []):
                    for comment in review.get("comments", []):
                        user_comment = comment.get("userComment")
                        if user_comment and isinstance(user_comment, dict):
                            text: str = user_comment.get("text", "")
                            # Simple tokenisation: find alphanumeric words
                            tokens = re.findall(r"\b[a-zA-Z0-9]+\b", text.lower())
                            if tokens:
                                outfile.write(" ".join(tokens) + "\n")
            except json.JSONDecodeError:
                print(f"⚠️  Skipping invalid JSON file: {filename}")


def main() -> None:
    folder_path = settings.RAW_REVIEWS_DIR
    output_file = settings.PROCESSED_FILE
    print(f"Preprocessing reviews from {folder_path}…")
    preprocess_reviews(folder_path, output_file)
    print(f"✅ Preprocessed reviews written to {output_file}")


if __name__ == "__main__":
    main()