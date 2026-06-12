import argparse
import os

from extraction.pdf_extractor import extract_text_from_pdf
from extraction.docx_extractor import extract_docx_content
from indexing.bm25_index import create_bm25_index
from indexing.semantic_index import create_embeddings, semantic_search
from preprocessing.chunker import chunk_text
from retrieval.hybrid_search import hybrid_search
from utils.file_loader import get_file_type, load_text_file


def load_document(file_path):
    file_type = get_file_type(file_path)

    if file_type == "pdf":
        return extract_text_from_pdf(file_path)
    if file_type == "docx":
        return extract_docx_content(file_path)
    if file_type == "txt":
        return load_text_file(file_path)

    raise ValueError(f"Unsupported file type: {file_type}")


def parse_args():
    parser = argparse.ArgumentParser(
        description="Run hybrid resume search on PDF, DOCX, or TXT files."
    )
    parser.add_argument(
        "file",
        nargs="?",
        default=os.path.join("Data", "uploaded_files", "Jils_Malaviya_CV.pdf"),
        help="Path to a PDF, DOCX, or TXT file",
    )
    return parser.parse_args()


def main():
    args = parse_args()
    file_path = args.file

    print(f"Loading file: {file_path}")
    text = load_document(file_path)

    chunks = chunk_text(text)
    bm25 = create_bm25_index(chunks)
    chunk_embeddings = create_embeddings(chunks)

    print("Loaded resume and built search indexes.")
    print("Type a question about the resume, or enter 'exit' to quit.\n")

    while True:
        query = input("Ask your question: ").strip()
        if query.lower() in ("", "exit", "quit", "q"):
            print("Exiting. Goodbye!")
            break

        answer_chunks = hybrid_search(
            query,
            bm25,
            chunk_embeddings,
            chunks,
            semantic_search,
            top_k=3,
        )

        print("\nRelevant text from resume:")
        for idx, (chunk, score) in enumerate(answer_chunks, start=1):
            print(f"\n[{idx}] score={score:.4f}\n{chunk}")
        print("\n---\n")


if __name__ == "__main__":
    main()
