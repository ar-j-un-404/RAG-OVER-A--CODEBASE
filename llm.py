from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate

llm = ChatOllama(
    model="qwen3:4b"
)

prompt = PromptTemplate.from_template(
    """
    You are a code assistant.

    Previous conversation:
    {history}

    Here is the relevant code:
    {context}

    User question:
    {question}

    Answer the current question using the relevant code and previous conversation when necessary
    """
)


def ask_llm(context, question,history):

    final_prompt = prompt.format(
        history=history,
        context=context,
        question=question
    )

    response = llm.invoke(final_prompt)

    return response.content