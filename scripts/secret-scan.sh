#!/bin/sh
set -eu
exec python3 -B "$(dirname "$0")/secret_scan.py" "$@"
