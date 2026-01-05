import psycopg2
import time

def test_query(port):
    conn = psycopg2.connect(
        host="localhost",
        port=port,
        database="distributed_db",
        user="postgres",
        password="pass"
    )
    cur = conn.cursor()

    start = time.time()
    cur.execute("SELECT SUM(amount) FROM orders")
    cur.fetchone()
    duration = time.time() - start

    cur.close()
    conn.close()
    return duration

print("db_node2 query time:", test_query(5434))
print("db_node3 query time:", test_query(5435))
