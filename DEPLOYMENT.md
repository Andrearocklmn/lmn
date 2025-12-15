# Deployment Checklist & Production Guide

Complete guide for deploying the application to production.

## Pre-Deployment Checklist

### Infrastructure
- [ ] Server with Docker and Docker Compose installed
- [ ] Sufficient disk space (minimum 10GB recommended)
- [ ] Database backup system in place
- [ ] Monitoring/logging solution configured
- [ ] SSL/TLS certificates obtained

### Application
- [ ] All code reviewed and tested
- [ ] Database migrations tested
- [ ] Environment variables configured
- [ ] Secrets stored securely (not in git)
- [ ] Health checks verified
- [ ] Performance tested under load

### Security
- [ ] Strong `SECRET_KEY` generated (minimum 32 characters)
- [ ] Database password changed from default
- [ ] Redis password secured
- [ ] CORS_ORIGINS configured for your domain only
- [ ] No debug mode enabled
- [ ] API endpoints protected/authenticated (if needed)
- [ ] Rate limiting configured (if needed)
- [ ] SSL/TLS configured

### Monitoring & Logging
- [ ] Log aggregation configured
- [ ] Health checks set up
- [ ] Alerts configured for failures
- [ ] Resource monitoring enabled
- [ ] Backup automation tested

## Production Environment Setup

### 1. Generate Secure Credentials

```bash
# Generate SECRET_KEY (Python)
python3 -c "import secrets; print(secrets.token_urlsafe(32))"

# Generate database password
python3 -c "import secrets; print(secrets.token_urlsafe(16))"

# Generate Redis password
python3 -c "import secrets; print(secrets.token_urlsafe(16))"
```

### 2. Create Production Environment File

```bash
cp .env.example .env.prod
```

Update with production values:

```env
# Application
APP_NAME=Backend API
APP_VERSION=1.0.0
DEBUG=false                    # CRITICAL: Must be false

# Server
HOST=0.0.0.0
PORT=8000

# Database (PostgreSQL)
POSTGRES_USER=<secure-user>
POSTGRES_PASSWORD=<secure-password>
POSTGRES_DB=app_db
DATABASE_URL=postgresql://<user>:<password>@postgres:5432/app_db
DATABASE_ECHO=false

# Redis
REDIS_PASSWORD=<secure-password>
REDIS_ENABLED=true

# Security
SECRET_KEY=<secure-key-from-above>      # 32+ characters
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# CORS
CORS_ORIGINS=["https://yourdomain.com"] # Your domain only

# Logging
LOG_LEVEL=WARNING                        # Less verbose in production
```

**Store this file securely - never commit to version control!**

### 3. Prepare Host System

```bash
# Update system
sudo apt-get update && sudo apt-get upgrade -y

# Create application directory
sudo mkdir -p /opt/app
sudo chown $USER:$USER /opt/app
cd /opt/app

# Clone repository
git clone <repository-url> .

# Create non-root user for application (optional but recommended)
sudo useradd -m -s /bin/false app_user
sudo chown -R app_user:app_user /opt/app
```

### 4. Set Up Persistent Data Directories

```bash
# Create data directories
mkdir -p /data/postgres
mkdir -p /data/redis

# Set proper permissions
chmod 700 /data/postgres
chmod 700 /data/redis
```

Update docker-compose volumes to use these paths:

```yaml
volumes:
  postgres:
    driver: local
    driver_opts:
      type: none
      o: bind
      device: /data/postgres
  redis:
    driver: local
    driver_opts:
      type: none
      o: bind
      device: /data/redis
```

### 5. Configure Docker Compose for Production

```bash
# Use the combined configuration
export COMPOSE_FILE=docker-compose.yml:docker-compose.prod.yml

# Load environment variables
export $(cat .env.prod | xargs)
```

### 6. Start Services

```bash
# Build images
docker-compose build

# Start services
docker-compose up -d

# Verify all services are running
docker-compose ps
```

### 7. Verify Deployment

```bash
# Check service health
curl http://localhost:8000/api/v1/health

# Check database connection
docker-compose exec backend python -c "from backend.core.database import SessionLocal; s = SessionLocal(); print('✓ Database connected')"

# Check Redis connection
docker-compose exec redis redis-cli ping

# View logs
docker-compose logs --tail=50
```

## Maintenance Tasks

### Daily Tasks
- [ ] Monitor application logs
- [ ] Check disk space
- [ ] Verify all services are healthy

### Weekly Tasks
- [ ] Backup database
- [ ] Review error logs
- [ ] Check resource usage
- [ ] Update dependencies (if needed)

### Monthly Tasks
- [ ] Full system backup
- [ ] Update base images
- [ ] Security audit
- [ ] Performance review

## Backup & Recovery

### Automated Backup Script

Create `/opt/app/backup.sh`:

```bash
#!/bin/bash
BACKUP_DIR="/data/backups"
DATE=$(date +%Y%m%d_%H%M%S)

mkdir -p $BACKUP_DIR

# Backup PostgreSQL
docker-compose exec -T postgres pg_dump -U postgres app_db | \
  gzip > $BACKUP_DIR/db_$DATE.sql.gz

# Backup Redis
docker-compose exec -T redis redis-cli BGSAVE

# Backup volumes
tar czf $BACKUP_DIR/volumes_$DATE.tar.gz /data/

# Keep only last 30 days
find $BACKUP_DIR -type f -mtime +30 -delete

echo "Backup completed: $BACKUP_DIR/db_$DATE.sql.gz"
```

Set up cron job:

```bash
# Add to crontab (runs daily at 2 AM)
0 2 * * * /opt/app/backup.sh >> /var/log/app-backup.log 2>&1
```

### Recovery Procedure

```bash
# Stop services
./scripts/docker-down.sh

# Restore database
./scripts/docker-restore-db.sh /data/backups/db_YYYYMMDD_HHMMSS.sql.gz

# Restore volumes (if needed)
cd /
tar xzf /data/backups/volumes_YYYYMMDD_HHMMSS.tar.gz

# Start services
docker-compose up -d
```

## Monitoring & Alerting

### Container Health Monitoring

```bash
# Check container status
watch -n 5 docker-compose ps

# Monitor resource usage
docker stats
```

### Log Aggregation

Configure centralized logging (ELK Stack, Grafana Loki, etc.):

```yaml
# Add to docker-compose.prod.yml
logging:
  driver: "json-file"
  options:
    max-size: "10m"
    max-file: "3"
    labels: "service=backend"
```

### Health Check Monitoring

Set up external health checks:

```bash
# Check every 5 minutes
*/5 * * * * curl -f http://your-domain:8000/api/v1/health || \
  mail -s "API Health Check Failed" ops@yourdomain.com
```

## Scaling & Performance

### Increase Backend Workers

Edit `docker-compose.prod.yml`:

```yaml
command: uvicorn backend.main:app --host 0.0.0.0 --port 8000 --workers 8
```

### Load Balancing (Nginx Example)

```nginx
upstream backend {
    server localhost:8001;
    server localhost:8002;
    server localhost:8003;
}

server {
    listen 80;
    server_name yourdomain.com;

    location / {
        proxy_pass http://backend;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

### Database Optimization

Connect to PostgreSQL and run:

```sql
-- Analyze query performance
ANALYZE;

-- Create indexes on frequently queried columns
CREATE INDEX idx_listings_status ON listings(status);
CREATE INDEX idx_market_history_listing_id ON market_history(listing_id);

-- Vacuum to optimize storage
VACUUM ANALYZE;
```

## Troubleshooting Production Issues

### Container Crashes

```bash
# Check logs
docker-compose logs backend

# Common causes:
# - Port already in use
# - Out of memory
# - Database connection failed
# - Unhandled exception
```

### Database Issues

```bash
# Check database status
docker-compose exec postgres pg_isready -U postgres

# Connection pool exhausted:
docker-compose restart postgres

# Disk space low:
docker-compose exec postgres psql -U postgres -c "SELECT * FROM pg_tablespace;"
```

### Memory Issues

```bash
# Check resource usage
docker stats

# Reduce container limits in docker-compose.prod.yml:
deploy:
  resources:
    limits:
      cpus: '2'
      memory: 2G
    reservations:
      cpus: '1'
      memory: 1G
```

### Network Issues

```bash
# Check service connectivity
docker-compose exec backend ping redis
docker-compose exec backend ping postgres

# Check network
docker network ls
docker network inspect app_network_prod
```

## Security Hardening

### 1. Restrict Network Access

```yaml
ports:
  - "127.0.0.1:8000:8000"  # Only localhost for backend
  - "127.0.0.1:5432:5432"  # Only localhost for postgres
```

Use reverse proxy (Nginx, HAProxy) for external access.

### 2. Update Base Images Regularly

```bash
docker-compose pull
docker-compose up -d
```

### 3. Remove Unnecessary Ports

Don't expose Redis and PostgreSQL to the internet.

### 4. Enable SSL/TLS

Use Let's Encrypt with Certbot for free certificates.

### 5. Regular Security Audits

```bash
# Check for vulnerabilities
docker run --rm -v /var/run/docker.sock:/var/run/docker.sock \
  aquasec/trivy image <image-name>
```

## Disaster Recovery Plan

### Backup Frequency
- Databases: Daily (automated)
- Full system: Weekly
- Off-site: Replicate to S3/cloud storage weekly

### Recovery Time Objectives (RTO)
- Target: < 1 hour for full recovery
- Database restoration: < 15 minutes

### Testing
- Monthly backup restoration tests
- Quarterly disaster recovery drills

## Deployment Rollback

### If Something Goes Wrong

```bash
# Stop current version
docker-compose down

# Switch to previous commit
git checkout <previous-commit>

# Restore database from backup (if needed)
./scripts/docker-restore-db.sh backup_previous.sql

# Start previous version
docker-compose up -d

# Verify
curl http://localhost:8000/api/v1/health
```

## Post-Deployment Verification

- [ ] All services running and healthy
- [ ] Database connectivity confirmed
- [ ] Redis connectivity confirmed
- [ ] API responding to requests
- [ ] Logs showing normal operation
- [ ] Health checks passing
- [ ] Monitoring alerts active
- [ ] Backups running on schedule

## Support & Escalation

### Critical Issues
1. Check container logs: `docker-compose logs`
2. Verify service status: `docker-compose ps`
3. Check system resources: `docker stats`
4. Review recent changes in git history

### Common Issues & Solutions

See TROUBLESHOOTING.md for detailed solutions.

## Documentation References

- DOCKER.md - Docker setup details
- QUICKSTART.md - Quick start guide
- scripts/README.md - Script documentation
- requirements.txt - Python dependencies

## Rollback Checklist

- [ ] Stop services gracefully
- [ ] Backup current database
- [ ] Restore previous database backup
- [ ] Checkout previous code version
- [ ] Rebuild Docker images
- [ ] Start services
- [ ] Verify all services healthy
- [ ] Run smoke tests
- [ ] Notify team

## Maintenance Window Checklist

Before any maintenance:
- [ ] Notify users
- [ ] Backup all data
- [ ] Document current state
- [ ] Have rollback plan ready
- [ ] Perform changes in staging first

After maintenance:
- [ ] Verify all services
- [ ] Run integration tests
- [ ] Check performance metrics
- [ ] Review logs for errors
- [ ] Notify users of completion

## Success Criteria

Your production deployment is successful when:
✓ All services are running and healthy  
✓ Database is accessible and responsive  
✓ API endpoints respond correctly  
✓ Logs show normal operation  
✓ Monitoring shows no errors  
✓ Backups are running automatically  
✓ Team can access documentation  
✓ Disaster recovery plan is tested  

Congratulations! Your application is production-ready. 🚀
