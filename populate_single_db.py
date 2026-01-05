import psycopg2
import random
from faker import Faker

conn = psycopg2.connect(
    dbname="distributed_db",
    user="postgres",
    password="pass",
    host="localhost",
    port=5433
)

cur = conn.cursor()
fake = Faker()

for _ in range(10000):
    cur.execute(
        "INSERT INTO orders (customer_id, order_date, amount) VALUES (%s,%s,%s)",
        (
            random.randint(1, 500),
            fake.date_between(start_date='-1y', end_date='today'),
            round(random.uniform(10, 1000), 2)
        )
    )

conn.commit()
cur.close()
conn.close()

print("Single DB populated with 10,000 records")
