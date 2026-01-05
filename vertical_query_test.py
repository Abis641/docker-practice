import psycopg2
import time

def connect(port):
    return psycopg2.connect(
        host="localhost",
        port=port,
        database="distributed_db",
        user="postgres",
        password="pass"
    )

start = time.time()

c1 = connect(5433)
c2 = connect(5434)
c3 = connect(5435)

cur1 = c1.cursor()
cur2 = c2.cursor()
cur3 = c3.cursor()

cur1.execute("SELECT order_id, customer_id FROM orders_identity LIMIT 1000")
rows1 = cur1.fetchall()

for r in rows1:
    order_id = r[0]

    cur2.execute("SELECT order_date FROM orders_date WHERE order_id=%s", (order_id,))
    cur3.execute("SELECT amount FROM orders_amount WHERE order_id=%s", (order_id,))

cur1.close(); cur2.close(); cur3.close()
c1.close(); c2.close(); c3.close()

print("Vertical join query time:", time.time() - start)
