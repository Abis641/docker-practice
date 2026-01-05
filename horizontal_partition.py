import psycopg2
import time

nodes = {
    "db_node1": (1,166,5433),
    "db_node2": (167,333,5434),
    "db_node3": (334,500,5435)
}

start = time.time()

for node,(low,high,port) in nodes.items():
    conn = psycopg2.connect(
        dbname="distributed_db",
        user="postgres",
        password="postgres",
        host="localhost",
        port=port
    )
    cur = conn.cursor()
    cur.execute(f"""
        INSERT INTO orders
        SELECT
            i,
            (i % 500) + 1,
            CURRENT_DATE - (i % 365),
            (random() * 1000)::DECIMAL(10,2)
        FROM generate_series(1,10000) i
        WHERE ((i % 500) + 1) BETWEEN {low} AND {high};
    """)
    conn.commit()
    conn.close()

end = time.time()
print("Horizontal partitioning time:", end-start)
