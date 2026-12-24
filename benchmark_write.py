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
n = 10000

total_unindexed_elapsed = 0.0
for _ in range(5):
    col.drop()
    data = generate_data(n)
    start = time.perf_counter()
    col.insert_many(data)
    end = time.perf_counter()
    elapsed = (end - start) * 1000
    print(f"Unindexed insert time: {elapsed:.3f} ms")
    total_unindexed_elapsed += elapsed

print(f"The average unindexed insert time: {total_unindexed_elapsed / 5:.3f} ms")

total_indexed_elapsed = 0.0
for _ in range(5):
    col.drop()
    col.create_index("studentid")
    data = generate_data(n)
    start = time.perf_counter()
    col.insert_many(data)
    end = time.perf_counter()
    index_elapsed = (end - start) * 1000
    print(f"Index insert time: {index_elapsed:.3f} ms")
    total_indexed_elapsed += index_elapsed

print(f"The average indexed insert time: {total_indexed_elapsed / 5:.3f} ms")