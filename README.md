# Real-Time E-Commerce Data Pipeline

## Overview

This project simulates a real-time e-commerce analytics system. It continuously processes incoming transactions, stores them in MongoDB, updates live business metrics, and exposes REST APIs (Swagger-enabled via FastAPI) to view insights such as:

- Live transactions
- Top-selling products
- Total revenue and sales metrics

The goal is to demonstrate real-time data processing, backend system design, and API-based analytics, similar to what is used in production e-commerce platforms.

## What This Project Is Built For (Layman Explanation)

Think of this as the backend brain of an e-commerce website:

1. Transactions keep coming in live (orders placed by users)

2. The system:
    - Validates each transaction
    - Stores valid ones
    - Rejects and logs invalid ones

3. At the same time, it keeps calculating:
    - Total revenue
    - Which products are selling the most

4. You can open a browser and see live data via APIs

In short:
  This system shows live sales activity and business insights in real time.


## Key Components  

1. Transaction Stream
2. Validator
3. Data Storage (MongoDB)
4. Metrics Engine
5. REST API (FastAPI)

## Available API Endpoints

1. Get Overall Metrics : GET /metrics

2. Get Top-Selling Products : GET /top-products?limit=10

3. Get Transactions : GET /transactions?category=Electronics&limit=3

## Invalid Transaction Logging

1. Invalid transactions are logged automatically

2. Log file: invalid_transactions.log

3. Helps in debugging bad or malformed data

## How to Run the Project

1. Start MongoDB (Docker)

```bash
docker run -d -p 27017:27017 --name ecommerce-mongo mongo
```

2. Create a virtual environment
```bash
python3 -m venv venv
```

3. Activate the virtual environment
On macOS / Linux
```bash
source venv/bin/activate
```

On Windows
```bash
venv\Scripts\activate
```

4. Install dependencies

```bash
pip install -r requirements.txt
```

3. Run the Real-Time Pipeline
```bash
cd ecommerce_pipeline
python main.py
```
Keep this terminal running.

4. Run FastAPI Server (New Terminal)

```bash
uvicorn api:app --reload
```

Open Swagger UI:

```bash
http://127.0.0.1:8000/docs
```


## Tech Stack
- Python
- FastAPI (REST APIs + Swagger UI)
- MongoDB (NoSQL database)
- Docker (MongoDB container)
- Logging (Python logging module)


## Author
Harish Nandi
