import pika
import json
import datetime

credentials = pika.PlainCredentials('nar', 'password123')

connection = pika.BlockingConnection(
    pika.ConnectionParameters(
        host='localhost',
        credentials=credentials
    )
)

channel = connection.channel()

channel.queue_declare(queue='carwash_events')

event = {
    "event_type": "car_wash_completed",
    "car_plate": "B1234AAA",
    "service": "premium wash",
    "timestamp": str(datetime.datetime.now())
}

channel.basic_publish(
    exchange='',
    routing_key='carwash_events',
    body=json.dumps(event)
)

print("event sent:", event)

connection.close()