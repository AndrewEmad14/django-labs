#!/bin/bash
#swap to you user name here
set -e
#remeber to close all instances and app using postgres before running the script
export PGPASSWORD=123456
export PGHOST=localhost
echo " Dropping database..."
dropdb -U postgres itidb

echo "Creating database..."
createdb -U postgres itidb

echo "Deleting migration files..."
find . -path "*/migrations/*.py" -not -name "__init__.py" -not -path "./venv/*" -delete

echo "Making migrations..."
python manage.py makemigrations

echo "Migrating..."
python manage.py migrate

echo "Done! Database reset complete."