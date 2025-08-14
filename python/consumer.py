from confluent_kafka import Consumer, KafkaError
import json

# Kafka configuration
conf = {
    'bootstrap.servers': 'localhost:9092',
    'group.id': 'banking-consumer-group',
    'auto.offset.reset': 'earliest'
}

consumer = Consumer(conf)
topic = "banking-transactions"
consumer.subscribe([topic])

# Threshold for suspicious transactions
FRAUD_THRESHOLD = 5000.0

try:
    while True:
        msg = consumer.poll(1.0)
        if msg is None:
            continue
        if msg.error():
            if msg.error().code() == KafkaError._PARTITION_EOF:
                continue
            else:
                print(f"❌ Error: {msg.error()}")
                break

        try:
            transaction = json.loads(msg.value().decode('utf-8'))
            tid = transaction['transaction_id']
            amount = transaction['amount']
            currency = transaction['currency']

            if amount > FRAUD_THRESHOLD:
                print(f"⚠️ Suspicious transaction {tid}: ${amount} {currency}")
            else:
                print(f"✅ Transaction {tid}: ${amount} {currency}")

        except json.JSONDecodeError:
            print("❌ Received malformed message")

except KeyboardInterrupt:
    pass
finally:
    consumer.close()
