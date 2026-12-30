from llama_index.core.llms import ChatMessage , MessageRole

from llm_factory.get_llm import get_ollama_llm

def get_answer(model_name, chat_history):
    llm = get_ollama_llm(model_name)
    messages = [
        ChatMessage(role=MessageRole.SYSTEM,content="your a helpful assisstant")
    ]

    messages.extend(
        ChatMessage(role=MessageRole[msg["role"].upper()],content=msg["content"])
        for msg in chat_history 
    )

    response = llm.chat(messages=messages)
    return response.message.content

# model_name = "llama3.1:latest"
# chat_history = [
#     {"role":"user","content":"Explain about pak and china relations"}
# ]
# response = get_answer(model_name,chat_history)
# print(response)





