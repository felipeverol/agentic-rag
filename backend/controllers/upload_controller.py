from backend.services.upload_services import UploadService  

class UploadController:
    
    @staticmethod
    async def upload(file):
        try:
            uploaded_file = await UploadService.upload_file(file)
            text = UploadService.read_file(uploaded_file)
            chunks = UploadService.chunk_file(text)
            _ = UploadService.store_embeddings(chunks)

            return {"message": "File uploaded and processed successfully!"}
        except Exception as e:
            return {"error": str(e)}