import pika
import json

credentials = pika.PlainCredentials('nar', 'password123')

connection = pika.BlockingConnection(
    pika.ConnectionParameters(
        host='localhost',
        credentials=credentials
    )
)

channel = connection.channel()

channel.queue_declare(queue='carwash_events')

def callback(ch, method, properties, body):
    event = json.loads(body)
    print("event received:", event)
    print(f"processing car wash for {event['car_plate']}")

channel.basic_consume(
    queue='carwash_events',
    on_message_callback=callback,
    auto_ack=True
)

print("waiting for events...")
channel.start_consuming()