#!/bin/sh
# Run the post-V-388 validation scripts omitted by check_/test_ discovery.
set -eu
cd "$(dirname "$0")/.."
for f in migration-field-loss migration-nested-extensions replication-residual determinant-gate; do
  echo "$f/review.py"
  python -B "$f/review.py"
done
