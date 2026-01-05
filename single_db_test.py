import psycopg2
import time

conn = psycopg2.connect(
    dbname="distributed_db",
    user="postgres",
    password="pass",
    host="localhost",
    port=5433
)
cur = conn.cursor()

start = time.time()
cur.execute("""
SELECT customer_id, SUM(amount)
FROM orders
GROUP BY customer_id
""")
cur.fetchall()
end = time.time()

print("Single DB Execution Time:", end - start)

cur.close()
conn.close()
