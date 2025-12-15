#!/bin/bash
# Script to backup PostgreSQL database

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

print_header() {
    echo -e "${BLUE}========================================${NC}"
    echo -e "${BLUE}$1${NC}"
    echo -e "${BLUE}========================================${NC}"
}

print_success() {
    echo -e "${GREEN}✓ $1${NC}"
}

print_warning() {
    echo -e "${YELLOW}⚠ $1${NC}"
}

print_error() {
    echo -e "${RED}✗ $1${NC}"
}

main() {
    print_header "PostgreSQL Database Backup"
    
    # Check if containers are running
    if ! docker-compose ps postgres | grep -q "Up"; then
        print_error "PostgreSQL container is not running"
        exit 1
    fi
    
    # Generate backup filename
    TIMESTAMP=$(date +%Y%m%d_%H%M%S)
    BACKUP_FILE="backup_${TIMESTAMP}.sql"
    
    # Get database name from environment
    POSTGRES_DB=${POSTGRES_DB:-app_db}
    
    echo "Creating backup of database: $POSTGRES_DB"
    echo "Output file: $BACKUP_FILE"
    echo ""
    
    # Perform backup
    docker-compose exec -T postgres pg_dump -U postgres "$POSTGRES_DB" > "$BACKUP_FILE"
    
    # Check file size
    FILE_SIZE=$(du -h "$BACKUP_FILE" | cut -f1)
    
    print_success "Database backup created successfully"
    echo "File: $BACKUP_FILE"
    echo "Size: $FILE_SIZE"
    echo ""
    print_warning "To restore this backup, run: ./scripts/docker-restore-db.sh $BACKUP_FILE"
}

main "$@"
