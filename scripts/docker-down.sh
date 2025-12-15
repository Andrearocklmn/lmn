#!/bin/bash
# Script to safely stop and clean up Docker containers

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

# Configuration
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_DIR="$(dirname "$SCRIPT_DIR")"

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
    print_header "Docker Cleanup"
    
    cd "$PROJECT_DIR"
    
    local remove_volumes=false
    
    # Check for --remove-volumes flag
    if [[ "$*" == *"--remove-volumes"* ]] || [[ "$*" == *"-v"* ]]; then
        print_warning "CAUTION: You are about to remove all volumes, including persistent data!"
        read -p "Are you sure you want to delete all data? (type 'yes' to confirm): " -r
        if [[ $REPLY == "yes" ]]; then
            remove_volumes=true
        else
            print_warning "Aborted. Data preserved."
            exit 0
        fi
    fi
    
    # Stop and remove containers
    echo "Stopping services..."
    docker-compose down $([ "$remove_volumes" = true ] && echo "-v" || echo "")
    
    if [ "$remove_volumes" = true ]; then
        print_success "All containers and volumes removed"
    else
        print_success "All containers stopped (data preserved)"
    fi
    
    echo ""
    print_success "Cleanup completed"
    
    if [ "$remove_volumes" = false ]; then
        echo "To remove volumes as well, run: $0 --remove-volumes"
    fi
}

main "$@"
