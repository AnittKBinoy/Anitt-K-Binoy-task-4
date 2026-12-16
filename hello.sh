#!/usr/bin/env bash

# Check if a name argument was provided
if [ -z "$1" ]; then
    echo "Usage: $0 <name>"
    exit 1
fi

NAME="$1"
# Get current date and time with timezone (e.g., Wed Dec 16 23:30:00 IST 2026)
CURRENT_TIME=$(date +"%a %b %d %H:%M:%S %Z %Y")

echo "Hello $NAME, right now the time is $CURRENT_TIME"
