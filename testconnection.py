import mysql.connector
from mysql.connector import Error
import sys

DB_CONFIG = {
    "host":     "localhost",
    "port":     3306,
    "database": "utel_bi",
    "user":     "root",          # change to your MySQL user
    "password": ""  # change to your MySQL password
}

def main():
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        print(conn)       
    except Error as e:
        sys.exit(f"Connection failed: {e}") 

if __name__ == "__main__":
    main()




