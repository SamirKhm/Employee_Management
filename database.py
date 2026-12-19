import os
from pymongo import MongoClient
from dotenv import load_dotenv
load_dotenv()

MONGO_URI=os.getenv("MONGO_URI")

if not MONGO_URI:
    raise ValueError("MONGO URI not found")

client = MongoClient(MONGO_URI)

db=client["company"]
emp=db["emp"]
users=db["users"]
print(client.admin.command("ping"))
emp.create_index("email",unique=True)
print("MONGO_DB connected sucessfully")