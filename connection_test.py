import os
from pymongo import MongoClient

URI = os.getenv("MONGODB_URI")
if not URI:
    raise ValueError("Set MONGODB_URI in your environment before running.")

try:
    print("Attempting to connect to MongoDB Atlas...")
    client = MongoClient(URI)

    client.admin.command("ping")
    print("Success! Successfully connected to your MongoDB cluster.")

    col = client["my_test_db"]["students"]
    col.insert_one({"name": "Alex", "student_id": "STU_1001"})
    print("Inserted Alex into the database!")

    found = col.find_one({"student_id": "STU_1001"})
    print("Found from MongoDB:", found)

    dbs = client.list_database_names()
    print("Existing databases in cluster:", dbs)
except Exception as e:
    print("Connection error:", e)