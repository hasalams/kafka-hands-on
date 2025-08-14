#!/bin/bash
topic=$1
if [ -z "$topic" ]; then
  echo "Usage: ./consume_messages.sh <topic-name>"
  exit 1
fi

docker exec -it kafka-broker kafka-console-consumer.sh \
  --bootstrap-server localhost:9092 \
  --topic $topic \
  --from-beginning
