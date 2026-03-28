#!/bin/bash
#swap to you user name here

#remeber to close all instances and app using postgres before running the script

echo " Dropping database..."
dropdb -U andrewemad itidb

echo "Creating database..."
createdb -U andrewemad itidb

echo "Deleting migration files..."
find . -path "*/migrations/*.py" -not -name "__init__.py" -not -path "./venv/*" -delete

echo "Making migrations..."
python manage.py makemigrations

echo "Migrating..."
python manage.py migrate

echo "✅ Done! Database reset complete."