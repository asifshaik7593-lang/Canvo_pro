from pymongo import MongoClient
from config.settings import Settings

Settings = Settings()

client = MongoClient(Settings.MONGO_DB_URL,tz_aware=True)
db = client[Settings.MONGO_DB_NAME]

def get_collection(name:str):
    return db[name]