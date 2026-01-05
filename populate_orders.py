import psycopg2
import random
from datetime import date, timedelta

conn = psycopg2.connect(
    host="localhost",
    port=5433,
    database="distributed_db",
    user="postgres",
    password="pass"
)

cur = conn.cursor()

for _ in range(10000):
    cur.execute(
        """
        INSERT INTO orders (customer_id, order_date, amount)
        VALUES (%s, %s, %s)
        """,
        (
            random.randint(1, 10000),
            date.today() - timedelta(days=random.randint(1, 365)),
            round(random.uniform(10, 500), 2)
        )
    )

conn.commit()
cur.close()
conn.close()

print("10,000 rows inserted into db_node1")
