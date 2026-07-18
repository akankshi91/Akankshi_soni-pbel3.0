import os
import pdfplumber


def extract_text_from_pdf(pdf_path):
    """
    Extract text from a single PDF file.
    """

    text = ""

    try:
        with pdfplumber.open(pdf_path) as pdf:

            for page in pdf.pages:

                page_text = page.extract_text()

                if page_text:
                    text += page_text + "\n"

    except Exception as e:

        print(f"Error reading {pdf_path}: {e}")


    return text



def read_all_resumes(folder_path):
    """
    Read all PDF resumes from a folder.
    """

    resumes = {}


    for file in os.listdir(folder_path):

        if file.lower().endswith(".pdf"):

            full_path = os.path.join(
                folder_path,
                file
            )

            resumes[file] = extract_text_from_pdf(
                full_path
            )


    return resumes



def read_uploaded_resumes(uploaded_files):
    """
    Read resumes uploaded through Streamlit.
    """

    resumes = {}


    for uploaded_file in uploaded_files:

        text = ""


        try:

            with pdfplumber.open(
                uploaded_file
            ) as pdf:


                for page in pdf.pages:

                    page_text = page.extract_text()


                    if page_text:

                        text += page_text + "\n"


        except Exception as e:

            print(
                f"Error reading {uploaded_file.name}: {e}"
            )


        resumes[uploaded_file.name] = text


    return resumes