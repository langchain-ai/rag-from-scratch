#!/usr/bin/env python3
"""
Morocco Document Translation Tool
CLI & Utility for translating French and Arabic documents into English.
Supports single files, batch folder translation, text snippets, and corpus language auditing.
"""

import os
import sys
import argparse
import pymupdf
from typing import Optional

from morocco_rag import DocumentTranslator, detect_language


def print_banner():
    print("=" * 75)
    print("   🌐  MOROCCO ARABIC & FRENCH DOCUMENT TRANSLATION TOOL")
    print("=" * 75)


def audit_corpus(directory: str = "Morroco"):
    """Audit the languages of all PDF files in the directory."""
    if not os.path.exists(directory):
        print(f"Directory '{directory}' not found.")
        return

    files = sorted([f for f in os.listdir(directory) if f.endswith(".pdf")])
    print(f"\nAuditing {len(files)} PDF documents in '{directory}'...\n")

    stats = {"en": 0, "fr": 0, "ar": 0, "scanned_or_empty": 0}
    file_details = []

    for f in files:
        full_path = os.path.join(directory, f)
        try:
            doc = pymupdf.open(full_path)
            total_pages = len(doc)
            sample_text = ""
            for i in range(min(5, total_pages)):
                sample_text += (doc[i].get_text() or "") + " "
            doc.close()

            clean_sample = sample_text.strip()
            if len(clean_sample) < 50:
                lang = "scanned_or_empty"
                stats["scanned_or_empty"] += 1
            else:
                lang = detect_language(clean_sample)
                stats[lang] = stats.get(lang, 0) + 1

            file_details.append((f, total_pages, lang))
        except Exception as e:
            file_details.append((f, 0, f"error: {e}"))

    # Print summary table
    print(f"{'Filename':<55} | {'Pages':<6} | {'Language'}")
    print("-" * 75)
    for fname, pages, lang in file_details:
        lang_str = {
            "fr": "🇫🇷 French",
            "ar": "🇲🇦 Arabic",
            "en": "🇬🇧 English",
            "scanned_or_empty": "📷 Scanned / Needs OCR"
        }.get(lang, lang)
        print(f"{fname[:53]:<55} | {pages:<6} | {lang_str}")

    print("\n" + "=" * 75)
    print("Corpus Summary:")
    print(f"  - Total Documents:       {len(files)}")
    print(f"  - English Documents:     {stats.get('en', 0)}")
    print(f"  - French Documents:      {stats.get('fr', 0)}")
    print(f"  - Arabic Documents:      {stats.get('ar', 0)}")
    print(f"  - Scanned/Vision OCR:    {stats.get('scanned_or_empty', 0)}")
    print("=" * 75 + "\n")


def translate_text_snippet(text: str, engine: str = "auto", source_lang: Optional[str] = None):
    translator = DocumentTranslator(engine=engine)
    print(f"\nTranslating input text using engine '{engine}'...")
    translated, detected = translator.translate_text(text, source_lang=source_lang, target_lang="en")
    print(f"\n[Detected Source Language]: {detected.upper()}")
    print("-" * 75)
    print(translated)
    print("-" * 75 + "\n")


def translate_pdf_file(
    file_path: str,
    out_path: Optional[str] = None,
    engine: str = "auto",
    max_pages: Optional[int] = None
):
    if not os.path.exists(file_path):
        print(f"Error: File '{file_path}' does not exist.")
        return

    translator = DocumentTranslator(engine=engine)
    doc = pymupdf.open(file_path)
    total_pages = len(doc)
    pages_to_process = min(max_pages, total_pages) if max_pages else total_pages

    print(f"\nProcessing '{os.path.basename(file_path)}' ({pages_to_process} of {total_pages} pages) with engine '{engine}'...")

    translated_pages = []
    for page_idx in range(pages_to_process):
        page = doc[page_idx]
        text = page.get_text() or ""
        clean_text = text.strip()
        page_num = page_idx + 1

        if not clean_text:
            translated_pages.append(f"--- Page {page_num} ---\n[Empty or Scanned Image Page]\n")
            continue

        lang = detect_language(clean_text)
        if lang in ("fr", "ar"):
            translated, src_lang = translator.translate_text(clean_text, source_lang=lang, target_lang="en")
            header = f"--- Page {page_num} (Translated from {src_lang.upper()} to EN) ---\n"
            translated_pages.append(header + translated + "\n")
            print(f"  Page {page_num}/{pages_to_process}: Translated from {src_lang.upper()} ({len(clean_text)} chars)")
        else:
            header = f"--- Page {page_num} (English Source) ---\n"
            translated_pages.append(header + clean_text + "\n")
            print(f"  Page {page_num}/{pages_to_process}: Already English ({len(clean_text)} chars)")

    doc.close()

    full_output = "\n".join(translated_pages)

    if out_path:
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(full_output)
        print(f"\n✅ Translation saved to: {out_path}\n")
    else:
        print("\n" + "=" * 75)
        print(full_output[:1500])
        if len(full_output) > 1500:
            print("... [Output truncated. Use --out <file> to save full text]")
        print("=" * 75 + "\n")


def batch_translate_directory(
    in_dir: str = "Morroco",
    out_dir: str = "Morroco_translated",
    engine: str = "auto",
    max_docs: Optional[int] = None,
    max_pages_per_doc: int = 5
):
    if not os.path.exists(in_dir):
        print(f"Error: Input directory '{in_dir}' does not exist.")
        return

    os.makedirs(out_dir, exist_ok=True)
    files = sorted([f for f in os.listdir(in_dir) if f.endswith(".pdf")])
    if max_docs:
        files = files[:max_docs]

    print(f"\nBatch translating French and Arabic documents from '{in_dir}' -> '{out_dir}'...")
    translated_count = 0

    for idx, f in enumerate(files, 1):
        in_path = os.path.join(in_dir, f)
        doc = pymupdf.open(in_path)
        sample = "".join(doc[i].get_text() or "" for i in range(min(3, len(doc))))
        doc.close()

        lang = detect_language(sample)
        if lang in ("fr", "ar"):
            out_file = os.path.join(out_dir, f"{os.path.splitext(f)[0]}_en.txt")
            print(f"\n[{idx}/{len(files)}] Translating non-English doc ({lang.upper()}): {f}")
            translate_pdf_file(
                file_path=in_path,
                out_path=out_file,
                engine=engine,
                max_pages=max_pages_per_doc
            )
            translated_count += 1
        else:
            print(f"[{idx}/{len(files)}] Skipping English doc: {f}")

    print(f"\n🎉 Batch translation complete! Translated {translated_count} documents to '{out_dir}/'.\n")


def main():
    parser = argparse.ArgumentParser(description="Morocco RAG French & Arabic Document Translation Tool")
    parser.add_argument("--stats", action="store_true", help="Audit languages across all documents in Morroco/")
    parser.add_argument("--dir", default="Morroco", help="Corpus directory (default: Morroco)")
    parser.add_argument("--file", help="Path to a single PDF document to translate")
    parser.add_argument("--out", help="Output file path for saving translated text")
    parser.add_argument("--text", help="Translate a specific text snippet directly")
    parser.add_argument("--batch", action="store_true", help="Batch translate French and Arabic documents in --dir")
    parser.add_argument("--out-dir", default="Morroco_translated", help="Output directory for batch translations")
    parser.add_argument("--engine", choices=["auto", "google", "llm", "mock", "offline"], default="auto", help="Translation engine")
    parser.add_argument("--max-pages", type=int, default=None, help="Max pages to translate per document")
    parser.add_argument("--max-docs", type=int, default=None, help="Max documents to process in batch mode")

    args = parser.parse_args()
    print_banner()

    if args.stats:
        audit_corpus(directory=args.dir)
    elif args.text:
        translate_text_snippet(args.text, engine=args.engine)
    elif args.file:
        translate_pdf_file(args.file, out_path=args.out, engine=args.engine, max_pages=args.max_pages)
    elif args.batch:
        batch_translate_directory(
            in_dir=args.dir,
            out_dir=args.out_dir,
            engine=args.engine,
            max_docs=args.max_docs,
            max_pages_per_doc=args.max_pages or 5
        )
    else:
        # Default action: run audit and show usage instructions
        audit_corpus(directory=args.dir)
        print("💡 Usage examples:")
        print("  1. Translate a document:")
        print("     python translate_documents.py --file Morroco/Loi-09-08-Fr.pdf --out Morroco_translated/Loi-09-08-EN.txt")
        print("  2. Translate text snippet:")
        print('     python translate_documents.py --text "Dahir n° 1-09-15 portant promulgation de la loi n° 09-08"')
        print("  3. Batch translate corpus:")
        print("     python translate_documents.py --batch --out-dir Morroco_translated/ --max-pages 5\n")


if __name__ == "__main__":
    main()

