#!/usr/bin/env python3
"""
Extract text from PDFs for authorship attribution analysis.
Uses pymupdf (fitz) for extraction.
"""

import fitz  # pymupdf
import os
import re
from pathlib import Path

# Base paths
BASE_DIR = Path("/Users/AlexUA/gitjawns/claude-files/nclc/author-identification-research")
RAW_PDF_DIR = BASE_DIR / "data" / "raw_pdfs"
EXTRACTED_DIR = BASE_DIR / "data" / "extracted_text"

def extract_text_from_pdf(pdf_path: Path) -> str:
    """Extract all text from a PDF file."""
    doc = fitz.open(pdf_path)
    text_parts = []

    for page_num in range(len(doc)):
        page = doc[page_num]
        text = page.get_text()
        text_parts.append(text)

    doc.close()
    return "\n\n".join(text_parts)

def clean_text(text: str) -> str:
    """Basic cleaning of extracted text."""
    # Normalize unicode quotes and dashes
    text = text.replace('"', '"').replace('"', '"')
    text = text.replace(''', "'").replace(''', "'")
    text = text.replace('–', '-').replace('—', '-')

    # Normalize whitespace (but preserve paragraph breaks)
    text = re.sub(r'[ \t]+', ' ', text)  # Multiple spaces/tabs to single space
    text = re.sub(r'\n{3,}', '\n\n', text)  # Multiple newlines to double

    # Remove page numbers that appear alone on lines (common patterns)
    text = re.sub(r'\n\s*\d{1,3}\s*\n', '\n', text)

    # Strip leading/trailing whitespace from lines
    lines = [line.strip() for line in text.split('\n')]
    text = '\n'.join(lines)

    return text.strip()

def count_words(text: str) -> int:
    """Count words in text."""
    words = text.split()
    return len(words)

def process_directory(input_dir: Path, output_dir: Path, category: str):
    """Process all PDFs in a directory."""
    results = []

    for pdf_file in sorted(input_dir.glob("*.pdf")):
        print(f"  Processing: {pdf_file.name}")

        # Extract text
        raw_text = extract_text_from_pdf(pdf_file)
        cleaned_text = clean_text(raw_text)

        # Save extracted text
        output_file = output_dir / f"{pdf_file.stem}.txt"
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(cleaned_text)

        # Track stats
        word_count = count_words(cleaned_text)
        results.append({
            'file': pdf_file.name,
            'output': output_file.name,
            'words': word_count,
            'category': category
        })
        print(f"    -> {word_count:,} words extracted")

    # Also handle any .txt files (like W8)
    for txt_file in sorted(input_dir.glob("*.txt")):
        print(f"  Copying: {txt_file.name}")

        with open(txt_file, 'r', encoding='utf-8') as f:
            text = f.read()

        cleaned_text = clean_text(text)

        output_file = output_dir / txt_file.name
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(cleaned_text)

        word_count = count_words(cleaned_text)
        results.append({
            'file': txt_file.name,
            'output': txt_file.name,
            'words': word_count,
            'category': category
        })
        print(f"    -> {word_count:,} words extracted")

    return results

def main():
    print("=" * 60)
    print("TEXT EXTRACTION FOR AUTHORSHIP ATTRIBUTION")
    print("=" * 60)

    all_results = []

    # Process each category
    categories = [
        ("saunders", "Saunders Solo"),
        ("wu", "Wu Solo"),
        ("joint", "Joint Works")
    ]

    for folder, label in categories:
        print(f"\n{label}:")
        print("-" * 40)

        input_dir = RAW_PDF_DIR / folder
        output_dir = EXTRACTED_DIR / folder

        results = process_directory(input_dir, output_dir, folder)
        all_results.extend(results)

    # Summary
    print("\n" + "=" * 60)
    print("EXTRACTION SUMMARY")
    print("=" * 60)

    # By category
    for folder, label in categories:
        cat_results = [r for r in all_results if r['category'] == folder]
        total_words = sum(r['words'] for r in cat_results)
        doc_count = len(cat_results)
        print(f"\n{label}:")
        print(f"  Documents: {doc_count}")
        print(f"  Total words: {total_words:,}")
        print(f"  Avg words/doc: {total_words // doc_count if doc_count > 0 else 0:,}")

    # Overall totals for baseline authors
    saunders_words = sum(r['words'] for r in all_results if r['category'] == 'saunders')
    wu_words = sum(r['words'] for r in all_results if r['category'] == 'wu')

    print("\n" + "-" * 40)
    print("BASELINE WORD COUNTS (Minimum: 2,500)")
    print("-" * 40)
    print(f"  Saunders baseline: {saunders_words:,} words {'✓' if saunders_words >= 2500 else '✗ BELOW MINIMUM'}")
    print(f"  Wu baseline: {wu_words:,} words {'✓' if wu_words >= 2500 else '✗ BELOW MINIMUM'}")

    # Per-document breakdown
    print("\n" + "-" * 40)
    print("PER-DOCUMENT WORD COUNTS")
    print("-" * 40)

    for folder, label in categories:
        print(f"\n{label}:")
        cat_results = [r for r in all_results if r['category'] == folder]
        for r in cat_results:
            print(f"  {r['file'][:45]:<45} {r['words']:>8,} words")

    print("\n" + "=" * 60)
    print("Extraction complete!")
    print(f"Output directory: {EXTRACTED_DIR}")
    print("=" * 60)

if __name__ == "__main__":
    main()
