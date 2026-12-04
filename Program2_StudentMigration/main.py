
from mysql_db import connect_mysql
from mongodb_db import connect_mongodb

students = [
    ("4BD23CS001", "Rahul", "CSE", 7, 8.5),
    ("4BD23CS002", "Priya", "CSE", 7, 9.0),
    ("4BD23CS003", "Arun", "ISE", 7, 8.2),
    ("4BD23CS004", "Neha", "ECE", 7, 8.8),
    ("4BD23CS005", "Kiran", "CSE", 7, 7.9)
]

print("COLLEGE STUDENT DATABASE MIGRATION")
print("----------------------------------")

# MySQL connection
mysql_conn = connect_mysql()
cursor = mysql_conn.cursor()

# Insert into MySQL
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    usn VARCHAR(20) PRIMARY KEY,
    name VARCHAR(50),
    department VARCHAR(20),
    semester INT,
    cgpa FLOAT
)
""")

for student in students:
    cursor.execute("""
    INSERT INTO students
    (usn, name, department, semester, cgpa)
    VALUES (%s, %s, %s, %s, %s)
    ON DUPLICATE KEY UPDATE
    name=VALUES(name),
    department=VALUES(department),
    semester=VALUES(semester),
    cgpa=VALUES(cgpa)
    """, student)

mysql_conn.commit()

print("\nMySQL: Student records inserted successfully")

# Retrieve from MySQL
cursor.execute("SELECT * FROM students")
mysql_records = cursor.fetchall()

print("\nMYSQL STUDENT RECORDS")
for record in mysql_records:
    print(record)

# MongoDB connection
mongo_client, collection = connect_mongodb()

# Insert into MongoDB
mongo_documents = [
    {
        "usn": s[0],
        "name": s[1],
        "department": s[2],
        "semester": s[3],
        "cgpa": s[4]
    }
    for s in students
]

for document in mongo_documents:
    collection.update_one(
        {"usn": document["usn"]},
        {"$set": document},
        upsert=True
    )

print("\nMongoDB: Student records inserted successfully")

# Retrieve from MongoDB
mongo_records = list(collection.find({}, {"_id": 0}))

print("\nMONGODB STUDENT RECORDS")
for record in mongo_records:
    print(record)

# Comparison
print("\nDATABASE COMPARISON")
print("MySQL records retrieved:", len(mysql_records))
print("MongoDB records retrieved:", len(mongo_records))

print("\nMySQL uses tables, rows and columns.")
print("MongoDB uses collections and documents.")
print("\nProgram executed successfully!")

cursor.close()
mysql_conn.close()
mongo_client.close()
