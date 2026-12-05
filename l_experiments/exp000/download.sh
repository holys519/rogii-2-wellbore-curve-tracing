#!/bin/bash
#!/bin/bash
set -euo pipefail

PROJECT_DIR="$(cd "$(dirname "$0")/../.." && pwd)"
RAW_DIR="$PROJECT_DIR/data/raw"
mkdir -p "$RAW_DIR"

KAGGLE_CONFIG_DIR="$PROJECT_DIR/.kaggle" kaggle competitions download \
  -c rogii-2-wellbore-curve-tracing \
  -p "$RAW_DIR"
