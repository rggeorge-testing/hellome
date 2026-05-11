#!/bin/bash
set -e

echo "Waiting for database..."
python << 'EOF'
import time
import psycopg2
import os

db_url = os.environ.get("DATABASE_URL", "")
for i in range(30):
    try:
        conn = psycopg2.connect(db_url)
        conn.close()
        print("Database is ready.")
        break
    except psycopg2.OperationalError:
        print(f"Waiting... ({i+1}/30)")
        time.sleep(1)
else:
    print("Database never became available.")
    exit(1)
EOF

echo "Running migrations..."
python manage.py migrate --noinput

echo "Seeding data..."
python manage.py seed_vendors

echo "Starting development server..."
exec python manage.py runserver 0.0.0.0:8000
