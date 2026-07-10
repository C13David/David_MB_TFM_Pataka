#!/usr/bin/env bash
set -euo pipefail

PYTHON_BIN="${PYTHON_BIN:-python}"
CHECKPOINT_FILE="${1:?Debes indicar CHECKPOINT_FILE}"
GEN_NAME="${2:?Debes indicar GEN_NAME, por ejemplo: hc_val_ep1000}"

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
BIGVSAN_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"

INPUT_DIR="${BIGVSAN_ROOT}/inference_inputs/neurovoz/hc_val"
OUTDIR="${BIGVSAN_ROOT}/generated/neurovoz/${GEN_NAME}"

mkdir -p "${OUTDIR}"

"${PYTHON_BIN}" "${BIGVSAN_ROOT}/inference.py" \
  --input_wavs_dir "${INPUT_DIR}" \
  --output_dir "${OUTDIR}" \
  --checkpoint_file "${CHECKPOINT_FILE}" \
  --iterations 1 \
  --adjustment_factor 0.0