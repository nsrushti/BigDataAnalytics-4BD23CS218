
import csv
import json
import os

print("=" * 55)
print("ONLINE SHOPPING WEBSITE DATA ANALYSIS")
print("=" * 55)

# 1. Read Structured Data from CSV
print("\n1. STRUCTURED DATA (CSV)")

with open("customers.csv", "r") as file:
    reader = csv.DictReader(file)
    customers = list(reader)

print("Customer Records:")
for customer in customers:
    print(customer)

# 2. Read Semi-structured Data from JSON
print("\n2. SEMI-STRUCTURED DATA (JSON)")

with open("transactions.json", "r") as file:
    transactions = json.load(file)

print("Transaction Records:")
for transaction in transactions:
    print(transaction)

# 3. Read Unstructured Data from TXT
print("\n3. UNSTRUCTURED DATA (TXT)")

with open("reviews.txt", "r") as file:
    reviews = file.readlines()

print("Customer Reviews:")
for review in reviews:
    print(review.strip())

# 4. Compare file sizes
print("\n4. STORAGE REQUIREMENT COMPARISON")

files = ["customers.csv", "transactions.json", "reviews.txt"]

for filename in files:
    size = os.path.getsize(filename)
    print(filename, ":", size, "bytes")

# 5. Summary
print("\n5. ANALYSIS SUMMARY")
print("CSV: Easy to organize and analyze.")
print("JSON: Supports flexible structured records.")
print("TXT: Requires text processing for analysis.")

print("\nProgram executed successfully!")
