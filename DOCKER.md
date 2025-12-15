# Docker Compose Setup Guide

This guide explains how to set up and run the entire application stack using Docker Compose.

## Prerequisites

- Docker (version 20.10+)
- Docker Compose (version 1.29+)
- Git

## Quick Start

### 1. Clone and Navigate to the Repository

```bash
cd /path/to/project
```

### 2. Set Up Environment Variables

Copy the example environment file and customize it for your needs:

```bash
cp .env.example .env
```

Edit `.env` to configure:
- Database credentials
- Redis settings
- Application settings
- Security keys

### 3. Start Services (Development)

```bash
docker-compose up -d
```

This will:
- Create PostgreSQL database container
- Create Redis cache container
- Build and start FastAPI backend
- Create all necessary volumes for data persistence
- Initialize the database schema

### 4. Verify Services are Running

```bash
# Check container status
docker-compose ps

# View logs
docker-compose logs -f

# Test backend health
curl http://localhost:8000/api/v1/health
```

### 5. Seed Database (Optional)

```bash
# Enter the backend container
docker-compose exec backend bash

# Run the seeding script
python scripts/seed-db.py

# Exit the container
exit
```

## Production Setup

### 1. Prepare Production Environment

```bash
cp .env.example .env.prod
```

Update `.env.prod` with production values:
- Strong `SECRET_KEY`
- Production database credentials
- Secure CORS origins
- Production logging level

### 2. Start Production Services

```bash
docker-compose -f docker-compose.yml -f docker-compose.prod.yml up -d
```

Or create a production `.env` file and use:

```bash
docker-compose -f docker-compose.prod.yml --env-file .env.prod up -d
```

### 3. Verify Production Services

```bash
docker-compose -f docker-compose.prod.yml ps
docker-compose -f docker-compose.prod.yml logs -f backend
```

## Service Architecture

### PostgreSQL (postgres)

- **Image**: postgres:16-alpine
- **Container**: project_postgres
- **Port**: 5432 (default)
- **Volume**: postgres_data (persistent)
- **Health Check**: pg_isready
- **Features**:
  - UUID extension enabled
  - Full-text search support (pg_trgm)
  - Automatic initialization script

### Redis (redis)

- **Image**: redis:7-alpine
- **Container**: project_redis
- **Port**: 6379 (default)
- **Volume**: redis_data (persistent)
- **Health Check**: redis-cli ping
- **Features**:
  - Password protection
  - Append-only file (AOF) persistence
  - Configurable max memory policy

### FastAPI Backend (backend)

- **Build**: Dockerfile (multi-stage)
- **Container**: project_backend
- **Port**: 8000 (default)
- **Volumes**: 
  - ./backend (code mount for development)
  - ./scripts (script mount)
- **Features**:
  - Auto-reload in development
  - Health checks
  - Automatic database initialization
  - Environment variable injection
  - Multi-worker in production

## Common Commands

### View Logs

```bash
# All services
docker-compose logs -f

# Specific service
docker-compose logs -f backend
docker-compose logs -f postgres
docker-compose logs -f redis
```

### Execute Commands in Containers

```bash
# Run Python script
docker-compose exec backend python scripts/seed-db.py

# Access PostgreSQL
docker-compose exec postgres psql -U postgres -d app_db

# Access Redis
docker-compose exec redis redis-cli

# Interactive shell
docker-compose exec backend bash
```

### Stop and Cleanup

```bash
# Stop services (preserves volumes)
docker-compose stop

# Start stopped services
docker-compose start

# Remove containers but preserve data
docker-compose down

# Remove everything including volumes (CAUTION!)
docker-compose down -v
```

## Database Management

### Initialize Database

Database tables are automatically created on backend startup. To manually initialize:

```bash
docker-compose exec backend python -c "from backend.core.database import create_tables; create_tables()"
```

### Reset Database

```bash
docker-compose exec backend python -c "from backend.core.database import drop_tables, create_tables; drop_tables(); create_tables()"
```

### Backup Database

```bash
docker-compose exec postgres pg_dump -U postgres app_db > backup.sql
```

### Restore Database

```bash
docker-compose exec -T postgres psql -U postgres app_db < backup.sql
```

## Troubleshooting

### Containers Won't Start

```bash
# Check logs
docker-compose logs

# Verify images are built
docker-compose config

# Force rebuild
docker-compose build --no-cache
```

### Database Connection Issues

```bash
# Check if PostgreSQL is healthy
docker-compose ps

# Test database connection
docker-compose exec backend python -c "from backend.core.database import SessionLocal; s = SessionLocal(); print('Connected!')"
```

### Redis Connection Issues

```bash
# Check Redis is running
docker-compose exec redis redis-cli ping

# Check Redis logs
docker-compose logs redis
```

### Port Already in Use

```bash
# Change ports in .env:
POSTGRES_PORT=5433
REDIS_PORT=6380
BACKEND_PORT=8001

# Then restart
docker-compose restart
```

### Rebuild and Restart

```bash
docker-compose down
docker system prune -f
docker-compose up -d --build
```

## Environment Variables

All services read from `.env` file. Key variables:

```
# Database
POSTGRES_USER=postgres
POSTGRES_PASSWORD=secure_password
POSTGRES_DB=app_db
DATABASE_ECHO=false

# Redis
REDIS_PASSWORD=secure_password
REDIS_ENABLED=true

# Application
DEBUG=false
SECRET_KEY=your-secret-key-here
APP_VERSION=1.0.0

# Server
HOST=0.0.0.0
PORT=8000
```

See `.env.example` for all available options.

## Development Workflows

### Adding New Python Dependencies

1. Update `requirements.txt`
2. Rebuild the image:
   ```bash
   docker-compose build backend
   docker-compose up -d backend
   ```

### Database Migrations with Alembic

```bash
# Create a new migration
docker-compose exec backend alembic revision --autogenerate -m "Add new table"

# Apply migrations
docker-compose exec backend alembic upgrade head
```

### Running Tests

```bash
docker-compose exec backend python -m pytest
```

## Production Best Practices

1. **Environment Variables**: Never commit `.env` files. Use `.env.example` as template.
2. **Secret Management**: Use a secrets manager for production credentials.
3. **Volume Backups**: Regularly backup persistent volumes:
   ```bash
   docker run --rm -v project_postgres_data:/data -v $(pwd):/backup \
     alpine tar czf /backup/postgres-backup.tar.gz -C /data .
   ```
4. **Logging**: Monitor container logs and set up log rotation.
5. **Updates**: Keep base images updated:
   ```bash
   docker-compose pull
   docker-compose up -d
   ```

## Networking

Services communicate via the `app_network` bridge network:
- `postgres:5432` - PostgreSQL service
- `redis:6379` - Redis service
- `backend:8000` - FastAPI backend

Internal service names (DNS) are available within the network.

## Volume Structure

### Development
- `postgres_data`: PostgreSQL data directory
- `redis_data`: Redis persistence file

### Production
- `postgres_data_prod`: Production PostgreSQL data
- `redis_data_prod`: Production Redis data

## Performance Tuning

### PostgreSQL
Modify `docker-compose.yml` postgres service:
```yaml
environment:
  POSTGRES_INITDB_ARGS: "-c shared_buffers=256MB -c max_connections=200"
```

### Redis
For larger datasets, adjust in `docker-compose.prod.yml`:
```bash
command: redis-server --maxmemory 512mb --maxmemory-policy allkeys-lru
```

### Backend
Increase workers in production:
```yaml
command: uvicorn backend.main:app --workers 8 --worker-class uvicorn.workers.UvicornWorker
```

## Support and Issues

For issues with Docker setup, check:
1. Docker daemon is running
2. Sufficient disk space for volumes
3. Port availability (use `lsof -i :PORT` to check)
4. Network connectivity
5. Environment variables are properly set
