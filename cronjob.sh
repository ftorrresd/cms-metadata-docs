#!/bin/bash

# Set error handling
set -e

# Configuration
REPO_PATH="/eos/user/c/cmsmeta/docs"
LOG_FILE="/eos/user/c/cmsmeta/docs_cronjob.log"
DATE=$(date '+%Y-%m-%d %H:%M:%S')

# Function for logging
log() {
    echo "[${DATE}] $1" | tee -a "${LOG_FILE}"
}

# Change to repository directory
cd "${REPO_PATH}"

# Log start of script
log "Starting automatic git sync"

# Fetch changes from remote
log "Fetching changes from remote..."
git fetch origin

# Generate overview tables
log "Generating overview tables..."
python3 scripts/create_overview_tables.py

# Check if there are local changes
if [[ -n "$(git status --porcelain)" ]]; then
    # There are changes to commit
    log "Local changes detected"
    
    # Add all changes
    git add -A
    
    # Commit changes with timestamp
    git commit -m "Automatic update from cronjob - ${DATE}"
    
    # Try to rebase on top of any remote changes
    log "Rebasing on top of remote changes..."
    if git rebase origin/master; then
        # Push changes
        log "Pushing changes..."
        git push origin master
        log "Changes successfully pushed"
    else
        # If rebase fails, abort it and log the error
        git rebase --abort
        log "ERROR: Could not rebase on top of remote changes"
        exit 1
    fi
else
    log "No local changes to commit"
    git pull origin master
fi

log "Script completed successfully"
