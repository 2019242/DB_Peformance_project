import pandas as pd
import pymongo
import time

# Load dataset
df = pd.read_csv("./data/student_dataset.csv")

# Connect to MongoDB (Docker)
client = pymongo.MongoClient("mongodb://localhost:27017/")
db = client["students_db"]
collection = db["students"]

# Convert to dictionary
data = df.to_dict("records")

start_time = time.time()

collection.insert_many(data)

end_time = time.time()

print("MongoDB Insert Time:", end_time - start_time, "seconds")

client.close()