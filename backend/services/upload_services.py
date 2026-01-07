from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import SupabaseVectorStore
from langchain_core.documents import Document
import fitz # PyMuPDF

from backend.ai.models.models import embeddings
from backend.db.client import supabase

class UploadService:
    
    @staticmethod
    async def upload_file(file):
        try:
            file_bytes = await file.read()
            supabase.storage.from_('documents').upload(
                file.filename, 
                file_bytes,
                file_options={"content-type": file.content_type}
                )
            return file_bytes
        except Exception as e:
            raise Exception(f"Failed to upload file: {str(e)}")

    @staticmethod    
    def read_file(file_bytes: bytes):
        try:
            doc = fitz.open(stream=file_bytes, filetype="pdf")
            pages = []

            for i, page in enumerate(doc):
                pages.append((i + 1, page.get_text()))

            return pages
        except Exception as e:
            raise Exception(f"Failed to read file: {str(e)}")

        
    @staticmethod    
    def chunk_file(pages, chunk_size=1000, overlap=200):
        try:
            splitter = RecursiveCharacterTextSplitter(
                chunk_size=chunk_size,
                chunk_overlap=overlap,
                separators=["\n\n", "\n", " ", ""]
            )

            documents = []

            for page_number, text in pages:
                chunks = splitter.split_text(text)
                for chunk in chunks:
                    documents.append(
                        Document(
                            page_content=chunk,
                            metadata={
                                "page": page_number
                            }
                        )
                    )

            return documents
        except Exception as e:
            raise Exception(f"Failed to chunk file: {str(e)}")

        
    @staticmethod    
    def store_embeddings(documents):
        try:
            vector_store = SupabaseVectorStore.from_documents(
                documents=documents,
                embedding=embeddings,
                client=supabase,
                table_name="documents",
                query_name="match_documents"
            )
            return vector_store
        except Exception as e:
            raise Exception(f"Failed to store embeddings: {str(e)}")