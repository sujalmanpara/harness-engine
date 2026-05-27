#!/usr/bin/env bash

# backup.sh - Creates a tar.gz backup of a directory with a timestamp in the filename.
# Usage: ./backup.sh <directory_path>

if [ "$#" -ne 1 ]; then
    echo "Usage: $0 <directory_path>" >&2
    exit 1
fi

DIR="$1"

if [ ! -d "$DIR" ]; then
    echo "Error: Directory '$DIR' does not exist." >&2
    exit 1
fi

# Build filename: basename of directory + timestamp + .tar.gz
BASENAME="$(basename "$DIR")"
TIMESTAMP="$(date +%Y%m%d_%H%M%S)"
BACKUP_FILE="${BASENAME}_${TIMESTAMP}.tar.gz"

tar -czf "$BACKUP_FILE" -C "$(dirname "$DIR")" "$BASENAME"

echo "$BACKUP_FILE"
