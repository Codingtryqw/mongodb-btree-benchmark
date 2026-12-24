# MongoDB Atlas B+-Tree Indexing Benchmark (SEG2102)

Scripts used to test MongoDB Atlas connectivity and compare unindexed vs. B+-Tree indexed read latency and bulk insert performance (`pymongo`, 5-run averages).

## Files
- `connection_test.py` — Atlas ping and basic read/write smoke test.
- `benchmark_read.py` — 5-trial read-latency benchmark (`N = 100, 1,000, 20,000, 50,000`) comparing `COLLSCAN` vs. `IXSCAN` on `studentid`.
- - To change the dataset size, edit `n` in `benchmark_write.py` or `dataset_sizes` in `benchmark_read.py`.
- `benchmark_write.py` — 5-trial `insert_many` benchmark (`N = 10,000`) with and without a `studentid` index.
- `.env.example` — Template for the `MONGODB_URI` environment variable.

## Prerequisites
- Python 3.13 and `pymongo`
- A **MongoDB Atlas** cluster (or MongoDB deployment using the WiredTiger storage engine) with a valid `MONGODB_URI`

## Setup
1. Install dependencies:
   ```text
   pip install pymongo
