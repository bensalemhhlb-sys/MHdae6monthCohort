#!/bin/sh
# macOS: double-click this file (it opens Terminal and runs the shared launcher).
cd "$(dirname "$0")" || exit 1
exec sh ./run-logsentinel.sh "$@"
