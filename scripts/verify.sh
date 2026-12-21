#!/bin/sh
set -eu
scripts=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd -P)
python3 -B "$scripts/setup.py" --verify "$@"
exec "$scripts/secret-scan.sh"
