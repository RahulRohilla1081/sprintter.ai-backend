from kafka import KafkaProducer
from kafka.admin import KafkaAdminClient, NewTopic
import json
import time
from dotenv import load_dotenv
load_dotenv()



# Define Kafka producer



def run_admin_task(topic_name, num_partitions=1, replication_factor=1):
    """Admin will ensure the topic exists (create if not)."""
    admin_client = KafkaAdminClient(bootstrap_servers="localhost:9092")
    existing_topics = admin_client.list_topics()
    if topic_name not in existing_topics:
        topic = NewTopic(
            name=topic_name,
            num_partitions=num_partitions,
            replication_factor=replication_factor
        )
        admin_client.create_topics([topic])
        print(f"✅ Created topic: {topic_name}")
    else:
        print(f"ℹ️ Topic already exists: {topic_name}")

    admin_client.close()


def publish_file_for_transcription(file_path, topic):
    # Run admin task before producing
    run_admin_task(topic)

    # Connect to Kafka broker
    producer = KafkaProducer(
    bootstrap_servers=['localhost:9092'],
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

# Produce a message
    future = producer.send(topic, {'file_path': file_path})
    try:
        record_metadata = future.get(timeout=10)
        print(f"✅ record sent")
    except KafkaError as e:
        print(f"❌ Error sending message: {e}")
    finally:
        producer.close()


# publish_file_for_transcription()