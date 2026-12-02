# pdf_metadata_check.py
# Read basic metadata (author, creator tool, producer, dates) from a PDF file.
# Used in Assignment 7 to inspect what information public PDF documents leak.
#
# Usage:
#   pip install PyPDF2
#   python pdf_metadata_check.py path/to/file.pdf

import argparse
import pprint

from PyPDF2 import PdfReader  # newer versions use PdfReader


def main():
    parser = argparse.ArgumentParser(description="Show PDF metadata")
    parser.add_argument("pdf_path", help="path to the PDF file")
    args = parser.parse_args()

    try:
        with open(args.pdf_path, "rb") as f:
            reader = PdfReader(f)
            print("Encrypted:", reader.is_encrypted)
            print("Pages:", len(reader.pages))

            info = reader.metadata
            if info:
                print("\nPDF Metadata:")
                pprint.pprint(dict(info))
            else:
                print("No metadata found")
    except Exception as e:
        print("Error:", str(e))


if __name__ == "__main__":
    main()
