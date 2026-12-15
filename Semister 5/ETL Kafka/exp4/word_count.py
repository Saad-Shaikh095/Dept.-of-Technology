
from kafka import KafkaConsumer, KafkaProducer
from collections import Counter
import re

consumer = KafkaConsumer(
    "word-input",
    bootstrap_servers=[
        "localhost:29092",
        "localhost:39092",
        "localhost:49092"
    ],
    auto_offset_reset="earliest",
    group_id="word-count-group",
    value_deserializer=lambda x: x.decode("utf-8")
)

producer = KafkaProducer(
    bootstrap_servers=[
        "localhost:29092",
        "localhost:39092",
        "localhost:49092"
    ],
    value_serializer=lambda x: x.encode("utf-8")
)

print("Word Count Service Started...")

for message in consumer:
    sentence = message.value.lower()
    words = re.findall(r'\b\w+\b', sentence)
    word_counts = Counter(words)

    for word, count in word_counts.items():
        result = f"{word}:{count}"
        producer.send("word-counts", result)
        print("Produced:", result)

    producer.flush()
