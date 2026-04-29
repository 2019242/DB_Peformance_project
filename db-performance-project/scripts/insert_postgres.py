import pandas as pd
import psycopg2
import time

# Load dataset
df = pd.read_csv("./data/student_dataset.csv")

# Connect to PostgreSQL (Docker)
conn = psycopg2.connect(
    host="localhost",
    database="students_db",
    user="admin",
    password="admin",
    port=5432
)

cur = conn.cursor()

start_time = time.time()

for _, row in df.iterrows():
    cur.execute("""
        INSERT INTO students (student_id, name, age, department, gpa, city)
        VALUES (%s, %s, %s, %s, %s, %s)
    """, (
        row.student_id,
        row.name,
        row.age,
        row.department,
        row.gpa,
        row.city
    ))

conn.commit()

end_time = time.time()

print("PostgreSQL Insert Time:", end_time - start_time, "seconds")

cur.close()
conn.close()