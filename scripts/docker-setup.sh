#!/bin/bash
# Docker setup script for the application
# Handles environment setup, container creation, and initialization

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Configuration
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_DIR="$(dirname "$SCRIPT_DIR")"
ENV_FILE="$PROJECT_DIR/.env"
ENV_EXAMPLE="$PROJECT_DIR/.env.example"

# Functions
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

check_requirements() {
    print_header "Checking Requirements"
    
    if ! command -v docker &> /dev/null; then
        print_error "Docker is not installed"
        exit 1
    fi
    print_success "Docker is installed"
    
    if ! command -v docker-compose &> /dev/null; then
        print_error "Docker Compose is not installed"
        exit 1
    fi
    print_success "Docker Compose is installed"
    
    echo ""
}

setup_environment() {
    print_header "Setting Up Environment"
    
    if [ ! -f "$ENV_FILE" ]; then
        if [ -f "$ENV_EXAMPLE" ]; then
            print_warning ".env file not found"
            read -p "Copy from .env.example? (y/n) " -n 1 -r
            echo ""
            if [[ $REPLY =~ ^[Yy]$ ]]; then
                cp "$ENV_EXAMPLE" "$ENV_FILE"
                print_success ".env created from template"
                print_warning "Please edit .env with your configuration"
            else
                print_error "Cannot proceed without .env file"
                exit 1
            fi
        else
            print_error ".env.example not found"
            exit 1
        fi
    else
        print_success ".env file exists"
    fi
    
    echo ""
}

start_services() {
    local env=$1
    
    if [ "$env" = "prod" ]; then
        print_header "Starting Production Services"
        cd "$PROJECT_DIR"
        docker-compose -f docker-compose.yml -f docker-compose.prod.yml up -d
    else
        print_header "Starting Development Services"
        cd "$PROJECT_DIR"
        docker-compose up -d
    fi
    
    print_success "Services started"
    echo ""
}

wait_for_services() {
    print_header "Waiting for Services to be Ready"
    
    local max_attempts=30
    local attempt=0
    
    # Wait for PostgreSQL
    echo -n "Waiting for PostgreSQL..."
    while [ $attempt -lt $max_attempts ]; do
        if docker-compose exec -T postgres pg_isready -U postgres > /dev/null 2>&1; then
            print_success "PostgreSQL is ready"
            break
        fi
        echo -n "."
        sleep 1
        ((attempt++))
    done
    
    if [ $attempt -eq $max_attempts ]; then
        print_error "PostgreSQL failed to start"
        return 1
    fi
    
    # Wait for Redis
    attempt=0
    echo -n "Waiting for Redis..."
    while [ $attempt -lt $max_attempts ]; do
        if docker-compose exec -T redis redis-cli ping > /dev/null 2>&1; then
            print_success "Redis is ready"
            break
        fi
        echo -n "."
        sleep 1
        ((attempt++))
    done
    
    if [ $attempt -eq $max_attempts ]; then
        print_error "Redis failed to start"
        return 1
    fi
    
    # Wait for Backend
    attempt=0
    echo -n "Waiting for Backend..."
    while [ $attempt -lt $max_attempts ]; do
        if curl -s http://localhost:8000/api/v1/health > /dev/null 2>&1; then
            print_success "Backend is ready"
            break
        fi
        echo -n "."
        sleep 1
        ((attempt++))
    done
    
    if [ $attempt -eq $max_attempts ]; then
        print_warning "Backend is not responding yet, but services are running"
    fi
    
    echo ""
}

initialize_database() {
    print_header "Initializing Database"
    
    docker-compose exec -T backend python -c "from backend.core.database import create_tables; create_tables()" 2>/dev/null
    print_success "Database tables created"
    
    echo ""
}

seed_database() {
    print_header "Seeding Database"
    
    read -p "Do you want to seed the database with sample data? (y/n) " -n 1 -r
    echo ""
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        docker-compose exec -T backend python scripts/seed-db.py
        print_success "Database seeded"
    else
        print_warning "Skipping database seeding"
    fi
    
    echo ""
}

print_status() {
    print_header "Service Status"
    
    docker-compose ps
    
    echo ""
    print_header "Access Information"
    
    echo -e "${GREEN}Backend API:${NC}"
    echo "  URL: http://localhost:8000"
    echo "  Health: http://localhost:8000/api/v1/health"
    echo "  Docs: http://localhost:8000/docs"
    echo ""
    echo -e "${GREEN}PostgreSQL:${NC}"
    echo "  Host: localhost"
    echo "  Port: 5432"
    echo "  User: postgres"
    echo ""
    echo -e "${GREEN}Redis:${NC}"
    echo "  Host: localhost"
    echo "  Port: 6379"
    echo ""
    echo -e "${GREEN}Useful Commands:${NC}"
    echo "  View logs: docker-compose logs -f"
    echo "  Access backend: docker-compose exec backend bash"
    echo "  Stop services: docker-compose stop"
    echo "  Remove services: docker-compose down"
    echo ""
}

cleanup_on_error() {
    print_error "Setup failed. Rolling back..."
    docker-compose down
    exit 1
}

# Main script
main() {
    print_header "Docker Setup for Backend Application"
    
    # Parse arguments
    ENV="dev"
    SEED=false
    
    while [[ $# -gt 0 ]]; do
        case $1 in
            --prod)
                ENV="prod"
                shift
                ;;
            --seed)
                SEED=true
                shift
                ;;
            --help)
                echo "Usage: $0 [OPTIONS]"
                echo ""
                echo "Options:"
                echo "  --prod    Setup production environment"
                echo "  --seed    Automatically seed database"
                echo "  --help    Show this help message"
                exit 0
                ;;
            *)
                print_error "Unknown option: $1"
                exit 1
                ;;
        esac
    done
    
    # Set up error trap
    trap cleanup_on_error ERR
    
    # Run setup steps
    check_requirements
    setup_environment
    start_services "$ENV"
    wait_for_services
    initialize_database
    
    if [ "$SEED" = true ]; then
        seed_database
    else
        read -p "Do you want to seed the database with sample data? (y/n) " -n 1 -r
        echo ""
        if [[ $REPLY =~ ^[Yy]$ ]]; then
            seed_database
        fi
    fi
    
    print_status
    
    echo -e "${GREEN}Setup completed successfully!${NC}"
}

# Run main function
main "$@"
