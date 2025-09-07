from langgraph.checkpoint.mongodb import MongoDBSaver
from pymongo import MongoClient

from app.configs.env import settings

client: MongoClient = MongoClient(settings.MONGODB_URI)

graph_checkpointer = MongoDBSaver(client)