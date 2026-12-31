
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile

from pypdf import PdfReader
from docx import Document as DocxDocument
from langchain_core.documents import Document


def read_file(file_name, file_bytes):

    documents = []
    extension = Path(file_name).suffix.lower()

    if extension == ".pdf":
        reader = PdfReader(BytesIO(file_bytes))

        for page_number, page in enumerate(reader.pages):
            text = page.extract_text()

            if text and text.strip():
                documents.append(
                    Document(
                        page_content=text,
                        metadata={
                            "source": file_name,
                            "page": page_number + 1
                        }
                    )
                )

    elif extension == ".txt":
        text = file_bytes.decode("utf-8", errors="ignore")

        if text.strip():
            documents.append(
                Document(
                    page_content=text,
                    metadata={"source": file_name}
                )
            )

    elif extension == ".docx":
        doc = DocxDocument(BytesIO(file_bytes))

        text = "\n".join(
            paragraph.text
            for paragraph in doc.paragraphs
            if paragraph.text.strip()
        )

        if text.strip():
            documents.append(
                Document(
                    page_content=text,
                    metadata={"source": file_name}
                )
            )

    return documents


def load_uploaded_documents(uploaded_files):

    documents = []

    for uploaded_file in uploaded_files:

        file_name = uploaded_file.name
        file_bytes = uploaded_file.getvalue()

        if file_name.lower().endswith(".zip"):

            with ZipFile(BytesIO(file_bytes)) as zip_file:

                for item in zip_file.infolist():

                    if item.is_dir():
                        continue

                    if Path(item.filename).suffix.lower() in [
                        ".pdf", ".txt", ".docx"
                    ]:

                        content = zip_file.read(item)

                        documents.extend(
                            read_file(item.filename, content)
                        )

        else:
            documents.extend(
                read_file(file_name, file_bytes)
            )

    return documents
