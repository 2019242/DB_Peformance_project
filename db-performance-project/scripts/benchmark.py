import time
import psycopg2
import pymongo
import matplotlib.pyplot as plt

# -------------------------
# PostgreSQL Connection
# -------------------------
pg_conn = psycopg2.connect(
    host="localhost",
    database="students_db",
    user="admin",
    password="admin",
    port=5432
)
pg_cur = pg_conn.cursor()

# -------------------------
# MongoDB Connection
# -------------------------
mongo_client = pymongo.MongoClient("mongodb://localhost:27017/")
mongo_db = mongo_client["students_db"]
mongo_col = mongo_db["students"]

# -------------------------
# SELECT TEST
# -------------------------
start = time.time()
pg_cur.execute("SELECT * FROM students WHERE gpa > 3.5")
pg_cur.fetchall()
pg_select = time.time() - start

start = time.time()
list(mongo_col.find({"gpa": {"$gt": 3.5}}))
mongo_select = time.time() - start

# -------------------------
# UPDATE TEST
# -------------------------
start = time.time()
pg_cur.execute("UPDATE students SET gpa = gpa + 0.1 WHERE city = 'Athens'")
pg_conn.commit()
pg_update = time.time() - start

start = time.time()
mongo_col.update_many({"city": "Athens"}, {"$inc": {"gpa": 0.1}})
mongo_update = time.time() - start

# -------------------------
# AGGREGATION TEST
# -------------------------
start = time.time()
pg_cur.execute("""
    SELECT city, AVG(gpa)
    FROM students
    GROUP BY city
""")
pg_cur.fetchall()
pg_agg = time.time() - start

start = time.time()
list(mongo_col.aggregate([
    {"$group": {"_id": "$city", "avg_gpa": {"$avg": "$gpa"}}}
]))
mongo_agg = time.time() - start

# -------------------------
# PRINT RESULTS
# -------------------------
print("\n--- PERFORMANCE RESULTS ---")

print("\nSELECT")
print("PostgreSQL:", pg_select)
print("MongoDB:", mongo_select)

print("\nUPDATE")
print("PostgreSQL:", pg_update)
print("MongoDB:", mongo_update)

print("\nAGGREGATION")
print("PostgreSQL:", pg_agg)
print("MongoDB:", mongo_agg)

# -------------------------
# GRAPH 1: SELECT
# -------------------------
plt.figure()
plt.bar(["PostgreSQL", "MongoDB"], [pg_select, mongo_select])
plt.title("SELECT Operation Performance")
plt.ylabel("Time (seconds)")
plt.savefig("select_performance.png")

# -------------------------
# GRAPH 2: UPDATE
# -------------------------
plt.figure()
plt.bar(["PostgreSQL", "MongoDB"], [pg_update, mongo_update])
plt.title("UPDATE Operation Performance")
plt.ylabel("Time (seconds)")
plt.savefig("update_performance.png")

# -------------------------
# GRAPH 3: AGGREGATION
# -------------------------
plt.figure()
plt.bar(["PostgreSQL", "MongoDB"], [pg_agg, mongo_agg])
plt.title("AGGREGATION Operation Performance")
plt.ylabel("Time (seconds)")
plt.savefig("aggregation_performance.png")

# Cleanup
pg_cur.close()
pg_conn.close()
mongo_client.close()

print("\nGraphs saved successfully!")