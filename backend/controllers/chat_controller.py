from backend.services.chat_services import ChatService

class ChatController:
    @staticmethod
    async def chat(query: str):
        response = await ChatService.chat(query)
        return {"response": response}