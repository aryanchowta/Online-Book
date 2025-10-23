import os
import pymysql

from dotenv import load_dotenv

load_dotenv()

HOST = os.getenv('DATABASE_HOST', '127.0.0.1')
PORT = int(os.getenv('DATABASE_PORT', 3306))
USER = os.getenv('DATABASE_USER', 'root')
PASSWORD = os.getenv('DATABASE_PASSWORD', '')

SQL_FILE = os.path.join(os.path.dirname(__file__), 'db_init.sql')

def run_sql_file(connection, sql_path):
    with open(sql_path, 'r', encoding='utf-8') as f:
        sql = f.read()
    # Split on delimiter; simple approach that works for our SQL
    statements = [s.strip() for s in sql.split(';') if s.strip()]
    with connection.cursor() as cur:
        for stmt in statements:
            cur.execute(stmt)
    connection.commit()

def main():
    print(f'Connecting to MySQL {USER}@{HOST}:{PORT}...')
    conn = pymysql.connect(host=HOST, port=PORT, user=USER, password=PASSWORD, autocommit=False)
    try:
        run_sql_file(conn, SQL_FILE)
        print('Database initialized from', SQL_FILE)
    finally:
        conn.close()

if __name__ == '__main__':
    main()
"""
Run this script to initialize the MySQL database using the bundled `db_init.sql`.
It uses the environment variables from .env (via dotenv) for connection.

Requires `mysql` CLI available in PATH.
"""
import os
import subprocess
from dotenv import load_dotenv

load_dotenv()

host = os.getenv('DATABASE_HOST', '127.0.0.1')
port = os.getenv('DATABASE_PORT', '3306')
user = os.getenv('DATABASE_USER', 'root')
password = os.getenv('DATABASE_PASSWORD', '')
sql_file = os.path.join(os.path.dirname(__file__), 'db_init.sql')

cmd = [
    'mysql',
    f'-h{host}',
    f'-P{port}',
    f'-u{user}',
    f'-p{password}',
]

print('Running:', ' '.join(cmd), ' <', sql_file)
try:
    # open the sql file and pass to mysql
    with open(sql_file, 'rb') as f:
        proc = subprocess.run(cmd, stdin=f, check=True)
    print('Database initialized successfully.')
except subprocess.CalledProcessError as e:
    print('Error running mysql CLI:', e)
except FileNotFoundError:
    print('mysql CLI not found. Ensure MySQL client is installed and in PATH.')
