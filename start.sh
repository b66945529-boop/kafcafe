#!/usr/bin/env bash
# KAF CAFÉ — one-command production start.
#   PORT        port to listen on (default 8080; Hugging Face needs 7860)
#   DATA_DIR    folder for the SQLite database, uploaded images and the secret key (default ./data)
#   ADMIN_USERNAME / ADMIN_PASSWORD   first admin, created automatically on a fresh database
#   KAFCAFE_SEED=0   skip demo content on a fresh database
set -e
cd "$(dirname "$0")"

export PORT="${PORT:-8080}"
export DATA_DIR="${DATA_DIR:-$(pwd)/data}"
mkdir -p "$DATA_DIR/uploads"

# First boot: importing the app creates the schema, seeds demo content and creates the first
# admin from ADMIN_USERNAME / ADMIN_PASSWORD when the database file does not exist yet.
python -c "from app import app; print('KAF CAFÉ ready on port', __import__('os').environ.get('PORT'))"

exec gunicorn --bind "0.0.0.0:${PORT}" --workers "${WEB_CONCURRENCY:-2}" --timeout 60 --access-logfile - app:app
