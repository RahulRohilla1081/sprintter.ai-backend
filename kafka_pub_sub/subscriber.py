from kafka import KafkaConsumer
import json
import os
from helper import start_transcription
from dotenv import load_dotenv

load_dotenv()

def transcribe_published_files_subscriber():
    # Connect to Kafka broker
    subscriber_topic=os.getenv("RECORDING_PUBLISHED_TOPIC", "recording-published-topic")
    subscribed_data = KafkaConsumer(
        subscriber_topic,
        bootstrap_servers="localhost:9092",
        auto_offset_reset="earliest",  # start from beginning if no offset
        enable_auto_commit=True,
        group_id="my-group",
        value_deserializer=lambda x: json.loads(x.decode("utf-8"))
    )

    print("Listening for messages...")
    for message in subscribed_data:
        file_path = message.value.get("file_path")
        if file_path and os.path.exists(file_path):
            start_transcription(file_path)
            print(f"Received and processing: {file_path}")
        else:
            print(f"⚠️ File path does not exist: {file_path}")


if __name__ == "__main__":
    transcribe_published_files_subscriber()
