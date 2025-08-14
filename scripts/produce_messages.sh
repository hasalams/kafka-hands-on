#!/bin/bash
topic=$1
if [ -z "$topic" ]; then
  echo "Usage: ./produce_messages.sh <topic-name>"
  exit 1
fi

docker exec -it kafka-broker kafka-console-producer.sh \
  --broker-list localhost:9092 \
  --topic $topic
