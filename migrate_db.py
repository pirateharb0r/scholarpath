
import sqlite3

DATABASE = "instance/scholarpath.db"

connection = sqlite3.connect(DATABASE)
cursor = connection.cursor()

columns = [
    row[1] for row in cursor.execute("PRAGMA table_info(opportunity)")
]

new_columns = {
    "organization": "VARCHAR(200)",
    "source_url": "VARCHAR(500)",
    "last_verified": "DATE",
    "is_verified": "BOOLEAN NOT NULL DEFAULT 0",
}

try:
    for column_name, column_type in new_columns.items():
        if column_name not in columns:
            cursor.execute(
                f"ALTER TABLE opportunity ADD COLUMN "
                f"{column_name} {column_type}"
            )
            print(f"Added {column_name} successfully.")
        else:
            print(f"{column_name} already exists.")

    connection.commit()
    print("Database migration completed.")

except sqlite3.Error:
    connection.rollback()
    raise

finally:
    connection.close()

