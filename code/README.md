# Code

Small scripts written or adapted while working on the course assignments.

| File | What it is | Origin |
|---|---|---|
| `kestrel/hello_world_official.hf` | Kestrel "Hello World" hunt: create a hunt session and list `process` entities | Official Kestrel tutorial example, kept for reference |
| `kestrel/hello_world.hf` | Builds an in-memory list of processes and filters browser processes with a STIX pattern (`process:name IN (...)`) | Adapted from the Kestrel tutorial, run in WSL (Ubuntu 22.04) |
| `pdf-metadata/pdf_metadata_check.py` | Prints page count, encryption status and metadata (author, creator, producer, dates) of a PDF | Written for Assignment 7 (document metadata OSINT). The hard-coded local file path was replaced with a command-line argument before publishing |

## Run

```bash
# Kestrel (WSL / Linux)
pip install kestrel-lang
kestrel code/kestrel/hello_world.hf

# PDF metadata
pip install PyPDF2
python code/pdf-metadata/pdf_metadata_check.py some_file.pdf
```

Kestrel tutorial: https://kestrel.readthedocs.io/en/latest/tutorial.html
