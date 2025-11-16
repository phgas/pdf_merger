import os
import shutil
import fitz


def get_pdf_files_in_folder(folder_path):
    pdf_files = [
        os.path.join(folder_path, file)
        for file in os.listdir(folder_path)
        if file.lower().endswith(".pdf")
    ]
    if not pdf_files:
        raise FileNotFoundError(f"No PDF files found in: {folder_path}")
    return pdf_files


def merge_pdfs(base_path, folder_path):
    base_path = os.path.abspath(base_path)
    folder_name = os.path.basename(folder_path.rstrip("/\\"))
    output_path = os.path.join(base_path, f"Vertraege_{folder_name}.pdf")

    pdf_files = get_pdf_files_in_folder(folder_path)
    pdf_files.sort()

    print(f"Merging {len(pdf_files)} PDFs in {folder_name} → {output_path}")

    try:
        result = fitz.open()
        for pdf in pdf_files:
            with fitz.open(pdf) as mfile:
                result.insert_pdf(mfile)
        result.save(output_path)
    except Exception as e:
        print(f"Error while merging PDFs in {folder_name}: {e}")
        return


def merge_all_subdirectories():
    base_path = os.path.abspath(os.getcwd())

    for entry in os.listdir(base_path):
        full_path = os.path.join(base_path, entry)

        if os.path.isdir(full_path):
            try:
                merge_pdfs(base_path, full_path)
                delete_folder(full_path)
            except FileNotFoundError:
                print(f"Skipping {entry}: no PDFs found.")


def delete_folder(folder_path):
    try:
        shutil.rmtree(folder_path)
        print(f"Deleted folder: {folder_path}")
    except Exception as e:
        print(f"Could not delete folder '{folder_path}': {e}")


def main():
    merge_all_subdirectories()


if __name__ == "__main__":
    main()
