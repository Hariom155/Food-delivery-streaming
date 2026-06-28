import json
import time

from kafka import KafkaProducer

from producer.order_generator import generate_order


producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda v: json.dumps(v).encode("utf-8")
)

TOPIC = "orders_topic"

print(" Kafka Producer Started...")

while True:
    order = generate_order()

    producer.send(TOPIC, value=order)
    producer.flush()

    print(order)

    time.sleep(1)