
from kafka import KafkaProducer

producer = KafkaProducer(
    bootstrap_servers=[
        "localhost:29092",
        "localhost:39092",
        "localhost:49092"
    ],
    value_serializer=lambda x: x.encode("utf-8")
)

print("Enter sentences (type exit to stop):")

while True:
    message = input("Enter message: ")

    if message.lower() == "exit":
        break

    producer.send("word-input", message)
    producer.flush()

    print("Sent:", message)

producer.close()
