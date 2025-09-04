import mysql.connector
from mysql.connector import Error
from dotenv import load_dotenv
import os

load_dotenv()
# Global variable for connection
_db_connection = None

def get_db_connection():
    global _db_connection

    if _db_connection is None or not _db_connection.is_connected():
        try:
            _db_connection = mysql.connector.connect(
                host=os.getenv("SQL_HOST"),     
                user=os.getenv("SQL_USER"),  
                password=os.getenv("SQL_PASSWORD"),
                database=os.getenv("SQL_DATABASE") 
            )
            print(f"✅ Connected to {os.getenv("SQL_DATABASE")} successfully")
        except Error as e:
            print(f"❌ Error while connecting to MySQL: {e}")
            _db_connection = None
    print(f"inside db {_db_connection}")
    return _db_connection
