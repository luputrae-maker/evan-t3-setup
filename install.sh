#!/bin/sh
set -eu
repo=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd -P)
exec python3 -B "$repo/scripts/setup.py" "$@"
