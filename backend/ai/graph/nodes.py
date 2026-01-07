from langchain.messages import HumanMessage
from backend.ai.models.models import llm
from backend.ai.tools.retriever import retrieve
from backend.ai.prompts.rewrite import REWRITE_PROMPT
from backend.ai.prompts.generate import GENERATE_PROMPT

def generate_query_or_respond(state):
    response = llm.bind_tools([retrieve]).invoke(state["messages"])
    return {"messages": [response]}

def rewrite_question(state):
    question = state["messages"][0].content
    prompt = REWRITE_PROMPT.format(question=question)
    response = llm.invoke([{"role": "user", "content": prompt}])
    return {"messages": [HumanMessage(content=response.content)]}

def generate_answer(state):
    question = state["messages"][0].content
    context = state["messages"][-1].content
    prompt = GENERATE_PROMPT.format(question=question, context=context)
    response = llm.invoke([{"role": "user", "content": prompt}])
    return {"messages": [response]}
