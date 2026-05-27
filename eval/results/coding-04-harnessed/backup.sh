#!/usr/bin/env bash
# backup.sh — Creates a tar.gz backup of a directory with a timestamp in the filename.
# Usage: ./backup.sh <directory_path>

set -euo pipefail

if [[ $# -ne 1 ]]; then
    echo "Usage: $0 <directory_path>" >&2
    exit 1
fi

DIR="$1"

if [[ ! -d "$DIR" ]]; then
    echo "Error: Directory '$DIR' does not exist." >&2
    exit 1
fi

# Resolve absolute path and get the directory name
DIR="$(cd "$DIR" && pwd)"
DIRNAME="$(basename "$DIR")"
TIMESTAMP="$(date +%Y%m%d_%H%M%S)"
BACKUP_FILE="${DIRNAME}_${TIMESTAMP}.tar.gz"

tar -czf "$BACKUP_FILE" -C "$(dirname "$DIR")" "$DIRNAME"

echo "$BACKUP_FILE"
