#!/bin/bash
# Script to restore PostgreSQL database from a backup file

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

print_error() {
    echo -e "${RED}✗ $1${NC}"
}

usage() {
    echo "Usage: $0 <backup-file>"
    echo ""
    echo "Restore PostgreSQL database from a backup file"
    echo ""
    echo "Example: $0 backup.sql"
    exit 1
}

main() {
    if [ -z "$1" ]; then
        print_error "No backup file specified"
        usage
    fi
    
    BACKUP_FILE="$1"
    
    if [ ! -f "$BACKUP_FILE" ]; then
        print_error "Backup file not found: $BACKUP_FILE"
        exit 1
    fi
    
    print_header "Restoring Database from Backup"
    
    # Check if containers are running
    if ! docker-compose ps postgres | grep -q "Up"; then
        print_error "PostgreSQL container is not running"
        exit 1
    fi
    
    # Restore the database
    echo "Restoring database from: $BACKUP_FILE"
    docker-compose exec -T postgres psql -U postgres -d postgres < "$BACKUP_FILE"
    
    print_success "Database restored successfully"
}

main "$@"
