from confluent_kafka import Producer
import json
import time
import random

# Kafka configuration
conf = {
    'bootstrap.servers': 'localhost:9092',
    'client.id': 'banking-producer'
}

producer = Producer(conf)
topic = "banking-transactions"

def delivery_report(err, msg):
    if err is not None:
        print(f"❌ Failed to deliver record {msg.key()}: {err}")
    else:
        print(f"✅ Record {msg.key()} delivered to {msg.topic()} [{msg.partition()}] at offset {msg.offset()}")

if __name__ == "__main__":
    for i in range(10):
        # Random amount between 1000 and 10000
        amount = round(random.uniform(1000, 10000), 2)
        transaction = {
            "transaction_id": i,
            "amount": amount,
            "currency": "USD",
            "timestamp": time.time()
        }
        producer.produce(
            topic=topic,
            key=str(i),
            value=json.dumps(transaction),
            callback=delivery_report
        )
        producer.poll(0)

    producer.flush()
