# Quick Start Guide

Get the entire application stack running in minutes!

## Prerequisites

- Docker Desktop (or Docker + Docker Compose)
- Git
- Terminal/Command Line

## 5-Minute Setup

### 1. Clone the Repository (if not already done)

```bash
git clone <repository-url>
cd <project-directory>
```

### 2. Run the Setup Script

```bash
# Make script executable (if needed)
chmod +x scripts/docker-setup.sh

# Run the setup script
./scripts/docker-setup.sh
```

The script will:
- ✓ Check Docker installation
- ✓ Create `.env` file from template
- ✓ Start PostgreSQL, Redis, and FastAPI
- ✓ Initialize database tables
- ✓ Ask if you want to seed sample data

### 3. Verify Everything is Running

```bash
# Check container status
docker-compose ps

# Test the API
curl http://localhost:8000/api/v1/health
```

You should see:
```json
{
  "status": "healthy",
  "service": "Backend API",
  "version": "1.0.0"
}
```

## Access the Application

- **API Documentation**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/api/v1/health
- **ReDoc**: http://localhost:8000/redoc

## Manual Setup (Alternative)

If the script doesn't work, follow these steps:

### 1. Create Environment File

```bash
cp .env.example .env
```

Edit `.env` if needed (defaults should work for development).

### 2. Start Services

```bash
docker-compose up -d
```

### 3. Initialize Database

```bash
docker-compose exec backend python -c "from backend.core.database import create_tables; create_tables()"
```

### 4. Seed Sample Data (Optional)

```bash
docker-compose exec backend python scripts/seed-db.py
```

## Common Commands

### View Application Logs

```bash
# All services
docker-compose logs -f

# Just the backend
docker-compose logs -f backend

# Just the database
docker-compose logs -f postgres

# Follow new logs
docker-compose logs -f --tail=50
```

### Access Services

```bash
# PostgreSQL database
docker-compose exec postgres psql -U postgres -d app_db

# Redis cache
docker-compose exec redis redis-cli

# Python shell in backend
docker-compose exec backend python

# Bash in backend container
docker-compose exec backend bash
```

### Check Service Status

```bash
# List all containers
docker-compose ps

# Inspect specific service
docker-compose ps backend

# Get service details
docker-compose inspect backend
```

### Stop and Start

```bash
# Stop all services (data persists)
docker-compose stop

# Start stopped services
docker-compose start

# Restart a service
docker-compose restart backend
```

### Stop and Cleanup

```bash
# Stop services (keep data)
./scripts/docker-down.sh

# Stop and DELETE all data
./scripts/docker-down.sh --remove-volumes
```

## Development Workflow

### 1. Make Code Changes

Edit files in `backend/` directory. Changes auto-reload in development mode.

### 2. Test Changes

```bash
# View logs to check for errors
docker-compose logs -f backend

# Test endpoints
curl http://localhost:8000/api/v1/health
```

### 3. Install New Dependencies

```bash
# Edit requirements.txt, then:
docker-compose build backend
docker-compose up -d backend
```

### 4. Check Database

```bash
# Access PostgreSQL
docker-compose exec postgres psql -U postgres -d app_db

# Example queries:
# \dt                          # List tables
# SELECT * FROM listings;      # View listings
# \q                           # Exit
```

## Database Management

### Backup Database

```bash
./scripts/docker-backup-db.sh
# Creates: backup_YYYYMMDD_HHMMSS.sql
```

### Restore from Backup

```bash
./scripts/docker-restore-db.sh backup_20231215_143022.sql
```

### Reset Database

```bash
# Drop and recreate tables
docker-compose exec backend python -c "from backend.core.database import drop_tables, create_tables; drop_tables(); create_tables()"
```

### Add Sample Data

```bash
docker-compose exec backend python scripts/seed-db.py
```

## Troubleshooting

### Containers Won't Start

```bash
# Check what's wrong
docker-compose logs

# Try rebuilding
docker-compose down
docker-compose build --no-cache
docker-compose up -d
```

### Port Already in Use

If ports 5432, 6379, or 8000 are already in use:

```bash
# Edit .env and change:
POSTGRES_PORT=5433
REDIS_PORT=6380
BACKEND_PORT=8001

# Then restart
docker-compose restart
```

### Database Connection Issues

```bash
# Check if PostgreSQL is healthy
docker-compose ps postgres

# Test connection
docker-compose exec postgres pg_isready -U postgres

# View PostgreSQL logs
docker-compose logs postgres
```

### Can't Access API

```bash
# Check if backend is running
docker-compose ps backend

# Check backend logs
docker-compose logs backend

# Test health endpoint
curl -v http://localhost:8000/api/v1/health
```

## Next Steps

### Learn the Project Structure

```
backend/
├── api/             # API endpoints
├── core/            # Configuration
├── models/          # Database models
├── schemas/         # Pydantic validators
├── services/        # Business logic
└── main.py          # FastAPI app
```

### Explore the Database

```bash
# Access PostgreSQL interactive shell
docker-compose exec postgres psql -U postgres -d app_db

# List all tables
\dt

# Describe a table
\d listings

# View sample data
SELECT * FROM listings LIMIT 5;

# Exit
\q
```

### Read the Documentation

- **Docker Setup**: See `DOCKER.md` for detailed Docker information
- **Scripts**: See `scripts/README.md` for script documentation
- **API Docs**: http://localhost:8000/docs (interactive Swagger UI)

### Make Your First Change

1. Edit `backend/main.py`
2. Add a new endpoint:
   ```python
   @app.get("/hello")
   async def hello():
       return {"message": "Hello, World!"}
   ```
3. View logs: `docker-compose logs -f backend`
4. Test it: `curl http://localhost:8000/hello`

## Production Deployment

### Setup Production Environment

```bash
./scripts/docker-setup.sh --prod
```

Or manually:

```bash
# Create production environment
cp .env.example .env.prod
# Edit .env.prod with production values

# Start with production config
docker-compose -f docker-compose.yml -f docker-compose.prod.yml up -d
```

### Key Differences

- Debug mode disabled
- Database password required
- Multiple worker processes
- Structured logging
- No code hot-reload

See `DOCKER.md` for complete production setup details.

## Getting Help

### Useful Resources

- `DOCKER.md` - Comprehensive Docker setup guide
- `scripts/README.md` - Script documentation
- `docker-compose logs` - Check container logs
- `docker-compose ps` - Check container status
- `http://localhost:8000/docs` - Interactive API documentation

### Check Service Health

```bash
# All services status
docker-compose ps

# PostgreSQL health
docker-compose exec postgres pg_isready -U postgres

# Redis health
docker-compose exec redis redis-cli ping

# Backend health
curl http://localhost:8000/api/v1/health
```

## Clean Up

### Stop Services

```bash
./scripts/docker-down.sh
```

### Remove Everything (INCLUDING DATA!)

```bash
./scripts/docker-down.sh --remove-volumes
```

### Remove Docker Images

```bash
docker-compose down --rmi all
```

## Tips & Tricks

### Speed Up Docker

```bash
# Prune unused Docker resources
docker system prune

# Clean up old images
docker image prune -a

# Clean up unused volumes
docker volume prune
```

### Monitor Resource Usage

```bash
docker stats
```

### Backup Entire Application State

```bash
# Backup database
./scripts/docker-backup-db.sh

# Backup code and config
tar czf app-backup.tar.gz backend/ scripts/ docker-compose*.yml .env
```

### Run Multiple Services

```bash
# Scale backend to 3 instances (load balancing)
docker-compose up -d --scale backend=3

# Note: You'll need a reverse proxy for this to work properly
```

## Excellent! You're Ready

Your development environment is now running with:
- ✓ PostgreSQL database
- ✓ Redis cache
- ✓ FastAPI backend
- ✓ All services communicating correctly
- ✓ Data persisting across restarts

Start building! 🚀
