
import sqlite3

DATABASE = "instance/scholarpath.db"

connection = sqlite3.connect(DATABASE)
cursor = connection.cursor()

columns = [
    row[1] for row in cursor.execute("PRAGMA table_info(opportunity)")
]

if "is_sample" not in columns:
    cursor.execute(
        "ALTER TABLE opportunity ADD COLUMN is_sample BOOLEAN NOT NULL DEFAULT 1"
    )
    print("Added is_sample column successfully.")
else:
    print("is_sample column already exists.")

connection.commit()
connection.close()
