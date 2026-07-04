#!/usr/bin/env bash
set -euo pipefail

: "${KAGGLE_API_TOKEN:?KAGGLE_API_TOKEN must be set to a Kaggle bearer token}"

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
RAW="${ROOT}/data/raw"
META="${ROOT}/metadata"
mkdir -p "${RAW}" "${META}"

download_dataset() {
  local ref="$1"
  local safe="$2"
  local out_zip="${RAW}/${safe}.zip"
  local out_dir="${RAW}/${safe}"

  curl -L -sS -H "Authorization: Bearer ${KAGGLE_API_TOKEN}" \
    -o "${out_zip}" \
    "https://www.kaggle.com/api/v1/datasets/download/${ref}"
  rm -rf "${out_dir}"
  mkdir -p "${out_dir}"
  unzip -q -o "${out_zip}" -d "${out_dir}"
  curl -sS -H "Authorization: Bearer ${KAGGLE_API_TOKEN}" \
    -o "${META}/${safe}.json" \
    "https://www.kaggle.com/api/v1/datasets/view/${ref}"
}

download_dataset "mominullptr/fifa-world-cup-2026-dataset" "mominullptr_fifa-world-cup-2026-dataset"
download_dataset "abecklas/fifa-world-cup" "abecklas_fifa-world-cup"
download_dataset "evangower/fifa-world-cup" "evangower_fifa-world-cup"

find "${RAW}" -maxdepth 2 -type f -name '*.csv' | sort

