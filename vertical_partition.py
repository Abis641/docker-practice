import psycopg2

conn1 = psycopg2.connect(dbname="distributed_db", user="postgres", password="postgres", host="localhost", port=5433)
conn2 = psycopg2.connect(dbname="distributed_db", user="postgres", password="postgres", host="localhost", port=5434)

cur1 = conn1.cursor()
cur2 = conn2.cursor()

for i in range(1,10001):
    cur1.execute("INSERT INTO orders_info VALUES (%s,%s,CURRENT_DATE)", (i,(i%500)+1))
    cur2.execute("INSERT INTO orders_amount VALUES (%s,%s)", (i,round(i*0.5,2)))

conn1.commit()
conn2.commit()
conn1.close()
conn2.close()
