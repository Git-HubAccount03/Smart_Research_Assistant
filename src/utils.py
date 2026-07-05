"""
Utility Functions
"""

import os


def print_header(message):
    print("\n" + "=" * 60)
    print(message)
    print("=" * 60)


def check_folder(folder_path):
    """
    Create folder if not exists
    """
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)


def get_pdf_files(folder_path):
    """
    Return all PDF files
    """
    pdf_files = []

    for file in os.listdir(folder_path):
        if file.endswith(".pdf"):
            pdf_files.append(os.path.join(folder_path, file))

    return pdf_files