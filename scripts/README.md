# Scripts Directory

This directory contains utility scripts for managing the Docker environment and database operations.

## Docker Management Scripts

### `docker-setup.sh`
Complete setup script that handles environment initialization, service startup, and database seeding.

**Usage:**
```bash
./scripts/docker-setup.sh                 # Interactive setup
./scripts/docker-setup.sh --prod          # Production setup
./scripts/docker-setup.sh --seed          # Setup with automatic seeding
./scripts/docker-setup.sh --help          # Show help
```

**What it does:**
- Checks Docker and Docker Compose installation
- Creates `.env` file from template if missing
- Starts all services (PostgreSQL, Redis, FastAPI)
- Waits for services to be healthy
- Initializes database tables
- Optionally seeds the database with sample data

### `docker-down.sh`
Safely stops and cleans up Docker containers and optionally removes volumes.

**Usage:**
```bash
./scripts/docker-down.sh                  # Stop services (keep data)
./scripts/docker-down.sh --remove-volumes # Stop and delete all data
./scripts/docker-down.sh -v               # Same as above
```

**Warning:** Using `--remove-volumes` deletes all persistent data!

### `docker-backup-db.sh`
Creates a complete backup of the PostgreSQL database.

**Usage:**
```bash
./scripts/docker-backup-db.sh
```

**Output:**
Creates a SQL dump file with timestamp, e.g., `backup_20231215_143022.sql`

### `docker-restore-db.sh`
Restores PostgreSQL database from a backup file.

**Usage:**
```bash
./scripts/docker-restore-db.sh backup_20231215_143022.sql
```

**Prerequisites:**
- Backup file must exist
- PostgreSQL container must be running

## Database Scripts

### `init-db.sh`
PostgreSQL initialization script that runs automatically when the database container starts.

**Features:**
- Creates PostgreSQL extensions (uuid-ossp, pg_trgm)
- Sets up application user permissions
- Configures database privileges

**Note:** This script is executed automatically by Docker, no manual execution needed.

### `seed-db.py`
Python script for populating the database with sample data for development and testing.

**Usage:**
```bash
# Direct execution (ensure database is running)
docker-compose exec backend python scripts/seed-db.py

# Or via docker-setup.sh
./scripts/docker-setup.sh --seed
```

**What it seeds:**
- 4 sample listings with various conditions
- Market history events (30 per listing group)
- Grade scores from PSA, CGC, and SGC
- Price snapshots from multiple sources
- 3 sample portfolios
- 2 sample trades

**Idempotent:** Script checks if data exists and skips seeding if already populated.

## Common Workflows

### Fresh Setup from Scratch
```bash
./scripts/docker-setup.sh
```

### Development Cycle
```bash
# 1. Start services
docker-compose up -d

# 2. Check status
docker-compose ps

# 3. View logs
docker-compose logs -f backend

# 4. Stop services
./scripts/docker-down.sh
```

### Database Operations
```bash
# Backup before making changes
./scripts/docker-backup-db.sh

# Seed with sample data
docker-compose exec backend python scripts/seed-db.py

# Restore from backup if needed
./scripts/docker-restore-db.sh backup_20231215_143022.sql
```

### Production Deployment
```bash
# Setup production environment
./scripts/docker-setup.sh --prod

# Backup before updates
./scripts/docker-backup-db.sh

# Perform updates
docker-compose -f docker-compose.prod.yml pull
docker-compose -f docker-compose.prod.yml up -d
```

## Script Features

### All scripts include:
- ✓ Color-coded output (Green=success, Red=error, Yellow=warning)
- ✓ Error handling and safe cleanup
- ✓ Usage information
- ✓ Progress feedback
- ✓ Status reporting

### Dependencies
- `bash` - All shell scripts require bash 4.0+
- `docker` - For container operations
- `docker-compose` - For service orchestration
- `python3` - For seed-db.py
- Standard utilities: `curl`, `psql`, `redis-cli`

## Troubleshooting

### Scripts fail with "command not found"
Ensure scripts are executable:
```bash
chmod +x scripts/*.sh
```

### Docker commands fail
Check if Docker daemon is running:
```bash
docker ps
```

### Permission denied errors
Run with sudo or add user to docker group:
```bash
sudo ./scripts/docker-setup.sh
# or
sudo usermod -aG docker $USER
```

### PostgreSQL backup too large
Compress the backup:
```bash
./scripts/docker-backup-db.sh > backup.sql
gzip backup.sql
```

### Need to reset everything
```bash
./scripts/docker-down.sh --remove-volumes
./scripts/docker-setup.sh
```

## Tips and Tricks

### Monitor services in real-time
```bash
docker-compose logs -f
```

### Access database directly
```bash
docker-compose exec postgres psql -U postgres -d app_db
```

### Access Redis CLI
```bash
docker-compose exec redis redis-cli
```

### Execute Python commands in backend
```bash
docker-compose exec backend python -c "print('Hello')"
```

### Check container resource usage
```bash
docker stats
```

### View detailed logs for a service
```bash
docker-compose logs --tail=100 backend
```

## Script Maintenance

To update scripts:
1. Test changes locally
2. Update both the script and this README
3. Commit to version control
4. Announce breaking changes in release notes

## Support

For issues with scripts:
1. Check error messages carefully
2. Review logs: `docker-compose logs`
3. Verify prerequisites are installed
4. Check network and port availability
5. Consult DOCKER.md for detailed information
