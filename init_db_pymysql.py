"""
Initialize MySQL database by executing the SQL file using PyMySQL.
This avoids requiring the `mysql` CLI to be installed.
"""
import os
from dotenv import load_dotenv
import pymysql

load_dotenv()

host = os.getenv('DATABASE_HOST', '127.0.0.1')
port = int(os.getenv('DATABASE_PORT', '3306'))
user = os.getenv('DATABASE_USER', 'root')
password = os.getenv('DATABASE_PASSWORD', '')
sql_file = os.path.join(os.path.dirname(__file__), 'db_init.sql')

with open(sql_file, 'r', encoding='utf-8') as f:
    sql = f.read()

conn = pymysql.connect(host=host, port=port, user=user, password=password, autocommit=True)
try:
    with conn.cursor() as cur:
        for statement in sql.split(';'):
            stmt = statement.strip()
            if not stmt:
                continue
            # execute each statement
            cur.execute(stmt)
    print('Database initialized via PyMySQL')
finally:
    conn.close()
