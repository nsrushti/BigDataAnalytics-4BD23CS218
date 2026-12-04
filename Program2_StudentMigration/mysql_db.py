
import mysql.connector

def connect_mysql():
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Sru@1234",
        database="CollegeDB",
        port=3306
    )
    return connection