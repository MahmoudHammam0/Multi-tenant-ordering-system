#!/bin/sh

echo "Database is ready (verified by healthcheck)"
echo "Running migrations..."

python manage.py migrate --noinput

echo "Starting Django server..."
python manage.py runserver 0.0.0.0:8000