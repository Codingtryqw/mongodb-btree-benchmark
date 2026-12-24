import os
import random
import time
from pymongo import MongoClient

URI = os.getenv("MONGODB_URI")
if not URI:
    raise ValueError("Set MONGODB_URI in your environment before running.")

client = MongoClient(URI)


def generate_data(n):
    return [
        {"studentid": f"STD_{i}", "score": random.randint(5, 100)}
        for i in range(1, n + 1)
    ]


db = client["dbms_benchmark"]
col = db["students_test"]

n = 50000
data = generate_data(n)
col.drop()
col.insert_many(data)
print(f"Successfully inserted {len(data)} documents into MongoDB!")

total_elapsed = 0.0
target = f"STD_{n}"
for _ in range(5):
    start = time.perf_counter()
    result = col.find_one({"studentid": target})
    end = time.perf_counter()
    elapsed = (end - start) * 1000
    print(f"Search time: {elapsed:.3f} ms")
    total_elapsed += elapsed
average_elapsed = total_elapsed / 5
print(f"The average elapsed: {average_elapsed:.3f} ms")

total_index_elapsed = 0.0
col.create_index("studentid")
for _ in range(5):
    index_start = time.perf_counter()
    index_result = col.find_one({"studentid": target})
    index_end = time.perf_counter()
    index_elapsed = (index_end - index_start) * 1000
    print(f"Indexed Search time: {index_elapsed:.3f} ms")
    total_index_elapsed += index_elapsed
average_index_elapsed = total_index_elapsed / 5
print(f"The average index elapsed: {average_index_elapsed:.3f} ms")