#!/bin/bash
topic=$1
if [ -z "$topic" ]; then
  echo "Usage: ./create_topic.sh <topic-name>"
  exit 1
fi

docker exec -it kafka-broker kafka-topics.sh \
  --create \
  --topic $topic \
  --bootstrap-server localhost:9092 \
  --partitions 1 \
  --replication-factor 1
