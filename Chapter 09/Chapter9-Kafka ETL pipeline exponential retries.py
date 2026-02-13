*************** Kafka ETL pipeline with exponential retry*****************

from kafka import KafkaConsumer, KafkaProducer
import time
import json
import random

# Kafka topic configuration
MAIN_TOPIC = "OrderEvents"
DLQ_TOPIC = "OrderEvents.DLQ"
RETRY_TOPIC = "OrderEvents.Retry"
SUCCESS_TOPIC = "OrderEvents.Success"

# Kafka clients
consumer = KafkaConsumer(
    MAIN_TOPIC,
    bootstrap_servers="localhost:9092",
    auto_offset_reset="earliest",
    value_deserializer=lambda v: json.loads(v.decode("utf-8"))
)

producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda v: json.dumps(v).encode("utf-8")
)

# Retry configuration
MAX_RETRIES = 5
BASE_BACKOFF = 2  # seconds

def process_message(message):
    """Simulated processing logic"""
    if "order_id" not in message:
        raise ValueError("Missing order_id")
    # Simulate transient failure
    if random.random() < 0.2:
        raise ConnectionError("Transient API failure")
    return True

# Main consumer loop
for msg in consumer:
    payload = msg.value
    retries = payload.get("retries", 0)

    try:
        process_message(payload)
        print(f"Processed successfully: {payload}")
        producer.send(SUCCESS_TOPIC, payload)
    except Exception as e:
        if retries < MAX_RETRIES:
            backoff = BASE_BACKOFF ** retries + random.uniform(0, 1)
            print(f"Retrying message {payload} after {backoff:.2f}s due to error: {e}")
            time.sleep(backoff)
            payload["retries"] = retries + 1
            payload["error"] = str(e)
            producer.send(RETRY_TOPIC, payload)
        else:
            payload["error"] = str(e)
            payload["failed_at"] = time.time()
            print(f"Sending to DLQ: {payload}")
            producer.send(DLQ_TOPIC, payload)
