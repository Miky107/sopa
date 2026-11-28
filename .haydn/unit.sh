#!/bin/sh
# The suite builds archives beside its sources, so run it on a copy.
set -eu
cp -a /repo /work/repo
cd /work/repo
git config --global --add safe.directory '*' 2>/dev/null || true
python -m unittest discover -s tests
