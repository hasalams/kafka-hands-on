# 📨 Apache Kafka Hands-On (Beginner Friendly)

This project is a **hands-on learning guide** for Apache Kafka, designed for beginners who want to set up and run Kafka locally using Docker.

> 📌 Goal: Learn core Kafka concepts, run it locally, and send/receive your first messages from the CLI.

---

## 📖 Kafka Basics

Apache Kafka is a **distributed event streaming platform**.  
Think of it like a highly scalable, fault-tolerant “post office” for real-time data.

**Key concepts:**
- **Topic** → named channel for messages (e.g., `orders`, `payments`)
- **Partition** → a topic is split into partitions for parallelism
- **Offset** → position of a message within a partition
- **Producer** → application that sends messages
- **Consumer** → application that reads messages
- **Broker** → Kafka server that stores and serves messages

---

## 🚀 Quick Start (5 minutes)

### **1. Clone the repo**
```bash
git clone https://github.com/hasalams/kafka-hands-on.git
cd kafka-hands-on