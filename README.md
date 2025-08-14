# 📨 Apache Kafka Hands-On (Beginner Friendly)

This project is a **hands-on learning guide** for Apache Kafka, designed for beginners who want to set up and run Kafka locally using Docker and Python.

> 📌 Goal: Learn core Kafka concepts, run Kafka locally, and simulate a real-world banking scenario with transactions, including basic fraud detection.

---

## 📖 Kafka Basics

Apache Kafka is a **distributed event streaming platform**.  
Think of it like a highly scalable, fault-tolerant “post office” for real-time data.

**Key concepts:**
- **Topic** → named channel for messages (e.g., `orders`, `payments`, `banking-transactions`)
- **Partition** → a topic is split into partitions for parallelism
- **Offset** → position of a message within a partition
- **Producer** → application that sends messages
- **Consumer** → application that reads messages
- **Broker** → Kafka server that stores and serves messages

---

## 🚀 Quick Start (5 minutes)

### **1. Clone the repo & navigate into it**
```bash
git clone https://github.com/hasalams/kafka-hands-on.git
cd kafka-hands-on
```

### 2. Run Kafka with Docker Compose
Ensure Docker Desktop is running. Then, from the project root, execute:
```bash
docker compose up -d
```
This command will start Kafka and Zookeeper in the background.

### 3. Create a Kafka Topic (optional)

The Python producer can auto-create the topic, but to create it manually:

```bash
docker exec -it kafka-broker kafka-topics.sh --create \
  --topic banking-transactions \
  --bootstrap-server localhost:9092 \
  --partitions 1 \
  --replication-factor 1
```

Check topics:
```bash
docker exec -it kafka-broker kafka-topics.sh --list --bootstrap-server localhost:9092
```

### Python Producer & Consumer (Banking Example)

Install dependencies
```bash
pip install -r requirements.txt
```

#### Producer
```bash
python python/producer.py
```

- Sends simulated banking transactions with random amounts between $1,000 and $10,000.
- Each transaction has:
    - `transaction_id`
    - `amount`
    - `currency`
    - `timestamp`

#### Consumer

```bash
python python/consumer.py
```

- Reads transactions from the banking-transactions topic.
- Performs a basic fraud detection check:
    - Flags transactions above $5,000 as suspicious.
    - Prints normal and suspicious transactions with clear indicators:
        - ✅ Normal transaction
        - ⚠️ Suspicious transaction

Example output:

```pgsql
✅ Transaction 0: $3120.5 USD
⚠️ Suspicious transaction 1: $7850.3 USD
✅ Transaction 2: $4200.0 USD
```

### Notes for Beginners
- You can modify `FRAUD_THRESHOLD` in `consumer.py` to change the fraud detection logic.
- The producer currently sends **10 random transactions** per run; you can adjust the count or add a loop to simulate continuous transactions.
- This setup uses **PLAINTEXT Kafka locally**, so it’s safe to experiment without configuring authentication or SSL.