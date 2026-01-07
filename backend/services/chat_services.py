from langchain_core.messages import AIMessage
from backend.ai.graph.builder import build_graph

class ChatService:
    graph = build_graph()

    @staticmethod
    async def chat(query: str) -> str:
        result =  ChatService.graph.invoke({
            "messages": [
                {"role": "user", "content": query}
            ]
        })
        
        messages = result.get("messages", [])

        for msg in reversed(messages):
            if isinstance(msg, AIMessage) and not msg.tool_calls:
                return msg.content

        raise ValueError("Nenhuma resposta final encontrada.")