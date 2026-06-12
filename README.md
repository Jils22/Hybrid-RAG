# RAG Project

A simple retrieval augmented generation demo project for hybrid search over resumes.

## Overview

This repository provides:
- PDF/DOCX/TXT file loading
- text chunking
- BM25 retrieval
- semantic search with SentenceTransformers
- hybrid scoring of BM25 and embeddings

## Requirements

Install dependencies from `requirements.txt` using the project virtual environment.

## Usage

1. Activate the virtual environment:
   - PowerShell: `ven\Scripts\Activate.ps1`
   - Command Prompt: `ven\Scripts\activate.bat`

2. Run the app:
   - `python app.py [path/to/document.pdf]`

3. Ask questions about the loaded document.

## Supported file types

- `.pdf`
- `.docx`
- `.txt`

## Project structure

- `app.py` - main CLI application
- `extraction/` - PDF and DOCX extractors
- `indexing/` - BM25 and semantic index builders
- `models/` - model initialization
- `preprocessing/` - text chunking
- `retrieval/` - hybrid search logic
- `utils/` - file loading helpers
- `Data/uploaded_files/` - sample document storage
