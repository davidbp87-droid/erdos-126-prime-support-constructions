#!/bin/sh
set -e
cd "$(dirname "$0")"
nice -n 10 python3 verify.py
if [ "$FULL" = "1" ]; then nice -n 10 python3 search126.py; fi
