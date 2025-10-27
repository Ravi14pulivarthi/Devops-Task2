import os
import time
import psycopg2
from psycopg2 import OperationalError

# Wait a bit for PostgreSQL to be ready
time.sleep(5)

DB_HOST = os.getenv("DB_HOST", "localhost")
DB_NAME = os.getenv("DB_NAME", "ravi_db")
DB_USER = os.getenv("DB_USER", "ravi")
DB_PASS = os.getenv("DB_PASS", "ravi123")

def connect():
    for i in range(10):
        try:
            conn = psycopg2.connect(
                host=DB_HOST,
                database=DB_NAME,
                user=DB_USER,
                password=DB_PASS
            )
            print("✅ Connected to PostgreSQL successfully!")
            return conn
        except OperationalError as e:
            print(f"⏳ Waiting for database... ({i+1}/10)")
            time.sleep(2)
    raise Exception("❌ Could not connect to the database.")

def main():
    conn = connect()
    cur = conn.cursor()

    # Create table if not exists
    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id SERIAL PRIMARY KEY,
            name VARCHAR(100),
            email VARCHAR(100)
        )
    """)

    # Insert Ravi’s record
    cur.execute("INSERT INTO users (name, email) VALUES (%s, %s) RETURNING id", ("Ravi Kumar", "ravi@example.com"))
    new_id = cur.fetchone()[0]
    conn.commit()
    print(f"✅ Inserted record with ID: {new_id}")

    # Read and print data
    cur.execute("SELECT * FROM users")
    rows = cur.fetchall()
    print("\n📋 Users in Database:")
    for row in rows:
        print(row)

    cur.close()
    conn.close()
    print("\n🚀 Task completed successfully!")

if __name__ == "__main__":
    main()
