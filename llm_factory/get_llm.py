from llama_index.llms.ollama import Ollama
from config.settings import Settings

settings = Settings()
OLLAMA_URL = settings.OLLAMA_URL

current_model_name = None
current_llm_instance = None


def get_ollama_llm(model_name: str):
    global current_model_name, current_llm_instance

    model_name = model_name.strip()

    if current_model_name == model_name and current_llm_instance is not None:
        return current_llm_instance

    llm = Ollama(
        base_url=OLLAMA_URL,
        model=model_name,
        request_timeout=600.0,
    )
    current_model_name = model_name
    current_llm_instance = llm
    return llm

check_llm = get_ollama_llm(model_name="llama3.1:latest ")
print(check_llm)
print(type(check_llm))