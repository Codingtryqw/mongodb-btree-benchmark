# MongoDB Atlas B+-Tree Indexing Benchmark (SEG2102)

Scripts used to test MongoDB Atlas connectivity and compare unindexed vs. B+-Tree indexed bulk insert performance (`pymongo`, 5-run averages).

## Files
- `connection_test.py` — Atlas ping and basic read/write smoke test.
- `benchmark_write.py` — 5-trial `insert_many` benchmark (`N = 10,000`) with and without a `studentid` index.
- `.env.example` — Template for the `MONGODB_URI` environment variable.

## Prerequisites
- Python 3.13 and `pymongo`
- A **MongoDB Atlas** cluster (or MongoDB deployment using the WiredTiger storage engine) with a valid `MONGODB_URI`

## Setup
1. Install dependencies:
   ```bash
   pip install pymongo