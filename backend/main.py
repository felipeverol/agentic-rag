from fastapi import FastAPI, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from backend.controllers.upload_controller import UploadController
from backend.controllers.chat_controller import ChatController

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/upload")
async def upload(file: UploadFile): 
    return await UploadController.upload(file)

@app.get("/chat")
async def chat(query: str):
    return await ChatController.chat(query)