from config.settings import Settings

settings = Settings()

def get_ollama_list():
    model_list = settings.OLLAMA_MODELS
    ollama_models = [model.strip() for model in model_list.split(",") if model.strip()]
    return ollama_models

check_ollama = get_ollama_list()
print(type(check_ollama))
print(check_ollama)