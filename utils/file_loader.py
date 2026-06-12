import os


def get_file_type(file_path):
    ext = os.path.splitext(file_path)[1].lower()
    if ext in (".pdf", ".docx", ".txt"):
        return ext.lstrip(".")
    raise ValueError(f"Unsupported file type: {ext}")


def load_text_file(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        return file.read()
    
