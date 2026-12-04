#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
for review in replication-policy-threshold allocation-policy-tolerance allocation-feasibility allocation-cancellation account-small-rate account-signed-zero account-nonzero-subnormal; do
  echo "$review/review.py"
  python -B "$review/review.py"
done
