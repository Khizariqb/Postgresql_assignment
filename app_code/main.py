import json
import psycopg2
from getpass import getpass
import os

# Find config.json inside ../config/
config_path = os.path.join(os.path.dirname(__file__), "..", "config", "config.json")
print("Loading config file:", config_path)

# Load database settings from config.json
with open(config_path, "r", encoding="utf-8") as f:
    config = json.load(f)

print("Config loaded:", config)

# Ask the user for the password  (it will not show the password on the screen)
username = input("Enter username: ")
password = getpass("Enter database password: ")

# Build connection parameters
conn_params = {
    "host": config["host"],
    "port": config["port"],
    "dbname": config["dbname"],
    "user": username,
    "password": password
}

print("Trying to connect to database...")

try:
    conn = psycopg2.connect(**conn_params)
    print("✅ Connected!")
    cur = conn.cursor()
    cur.execute("SELECT version();")
    version = cur.fetchone()[0]
    print("PostgreSQL version:", version)
    cur.close()
    conn.close()
except Exception as e:
    print("❌ Error while connecting:", e)
