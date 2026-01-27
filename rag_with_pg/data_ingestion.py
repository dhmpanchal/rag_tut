from .vector_helper import VectorHelper
from langchain_community.document_loaders import PyPDFLoader, PyMuPDFLoader, TextLoader
from pathlib import Path

class DataIngestion:
    def __init__(self, file_path: str):
        self.file_path = file_path
        self.vector_helper = VectorHelper()

    def load_document(self):
        document = PyMuPDFLoader(file_path=str(Path(self.file_path)))
        docs = document.load() 
        return docs

    def run_data_ingestion_pipeline(self):
        docs = self.load_document()
        print(docs)