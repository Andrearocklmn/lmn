#!/bin/bash
# Database initialization script for PostgreSQL
# This script is automatically executed when the PostgreSQL container starts

set -e

echo "=== Database Initialization Script ==="
echo "PostgreSQL User: $POSTGRES_USER"
echo "PostgreSQL Database: $POSTGRES_DB"

# Create extensions
psql -v ON_ERROR_STOP=1 --username "$POSTGRES_USER" --dbname "$POSTGRES_DB" <<-EOSQL
    -- Enable useful extensions
    CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
    CREATE EXTENSION IF NOT EXISTS "pg_trgm";
    
    -- Create application user if not the postgres user
    DO \$\$
    BEGIN
      IF '$POSTGRES_USER' != 'postgres' THEN
        CREATE USER app_user WITH PASSWORD 'app_password';
        GRANT CONNECT ON DATABASE "$POSTGRES_DB" TO app_user;
        GRANT USAGE ON SCHEMA public TO app_user;
        GRANT CREATE ON SCHEMA public TO app_user;
        ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT SELECT, INSERT, UPDATE, DELETE ON TABLES TO app_user;
        ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT USAGE, SELECT ON SEQUENCES TO app_user;
      END IF;
    END
    \$\$;
    
    GRANT ALL PRIVILEGES ON DATABASE "$POSTGRES_DB" TO "$POSTGRES_USER";
EOSQL

echo "=== Database Initialization Complete ==="
