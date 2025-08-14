#!/bin/bash
topic=$1
if [ -z "$topic" ]; then
  echo "Usage: ./create_topic.sh <topic-name>"
  exit 1
fi

if ! docker ps --format '{{.Names}}' | grep -q "kafka-broker"; then
  echo "Error: kafka-broker container is not running."
  exit 1
fi

echo "Waiting for kafka-broker to be ready..."
sleep 10 # Give Kafka time to fully start up

docker exec -it kafka-broker kafka-topics.sh \
  --create \
  --topic "$topic" \
  --bootstrap-server kafka:9092 \
  --partitions 1 \
  --replication-factor 1
