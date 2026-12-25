import getpass
import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password=getpass.getpass("Mot de passe MySQL : "),
    database="olist",
)
cur = conn.cursor()
cur.execute("""
    SELECT TABLE_NAME, COLUMN_NAME, DATA_TYPE
    FROM information_schema.COLUMNS
    WHERE TABLE_SCHEMA = 'olist'
    ORDER BY TABLE_NAME, ORDINAL_POSITION
""")

schema = {}
for table, column, dtype in cur.fetchall():
    schema.setdefault(table, []).append(f"{column} ({dtype})")

with open("schema.txt", "w", encoding="utf-8") as f:
    for table, columns in schema.items():
        f.write(f"{table} : {', '.join(columns)}\n")

conn.close()