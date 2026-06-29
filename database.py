"""import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

def get_db_connection(use_database=True):
    try:
        conn = mysql.connector.connect(
            host="127.0.0.1",
            user="root",
            password="root",  # Hardcoded for confirmation
            database="TravelBot" if use_database else None,
            connect_timeout=5
        )
        return conn
    except mysql.connector.Error as err:
        print(f"CRITICAL DATABASE ERROR: {err}")
        return None"""
import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

def get_db_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "127.0.0.1"),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", "root"),
        database=os.getenv("DB_NAME", "TravelBot"),
        connect_timeout=5
    )