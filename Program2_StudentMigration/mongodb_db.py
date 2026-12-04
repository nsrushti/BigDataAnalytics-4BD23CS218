
from pymongo import MongoClient

def connect_mongodb():
    client = MongoClient("mongodb://localhost:27017")

    database = client["CollegeDB"]
    collection = database["students"]

    return client, collection

