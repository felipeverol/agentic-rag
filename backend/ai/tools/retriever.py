from langchain_core.tools import tool
from langchain_core.documents import Document

from backend.db.client import supabase
from backend.ai.models.models import embeddings

@tool(response_format="content_and_artifact")
def retrieve(query: str):
    """Retrieve information related to a query."""

    # 1️⃣ Gera embedding da query
    query_embedding = embeddings.embed_query(query)

    # 2️⃣ Chama RPC do Supabase
    response = supabase.rpc(
        "match_documents",
        {
            "query_embedding": query_embedding,
            "match_count": 3,
            "filter": {}
        }
    ).execute()

    if not response.data:
        return "Nenhum documento encontrado.", []

    # 3️⃣ Converte para Documents
    documents = [
        Document(
            page_content=row["content"],
            metadata=row.get("metadata", {})
        )
        for row in response.data
    ]

    # 4️⃣ Serializa para o LLM
    serialized = "\n\n".join(
        f"Source: {doc.metadata}\nContent: {doc.page_content}"
        for doc in documents
    )

    return serialized, documents