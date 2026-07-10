#!/usr/bin/env bash
set -euo pipefail

PYTHON_BIN="${PYTHON_BIN:-python}"
RUN_NAME="${1:?Debes indicar RUN_NAME, por ejemplo: hc_v1}"

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
BIGVSAN_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"
PROJECT_ROOT="$(cd "${SCRIPT_DIR}/../../.." && pwd)"

OUTDIR="${BIGVSAN_ROOT}/runs/pc_gita/${RUN_NAME}"
mkdir -p "${OUTDIR}"

"${PYTHON_BIN}" "${BIGVSAN_ROOT}/train.py" \
  --config "${BIGVSAN_ROOT}/configs/pataka_hc.json" \
  --input_wavs_dir "${PROJECT_ROOT}/data/pataka/pc_gita/normalizado/BigVSAN" \
  --input_training_file "${BIGVSAN_ROOT}/filelists/pc_gita/pataka_hc_train.txt" \
  --input_validation_file "${BIGVSAN_ROOT}/filelists/pc_gita/pataka_hc_val.txt" \
  --list_input_unseen_wavs_dir "${PROJECT_ROOT}/data/pataka/pc_gita/normalizado/BigVSAN" \
  --list_input_unseen_validation_file "${BIGVSAN_ROOT}/filelists/pc_gita/pataka_hc_val.txt" \
  --checkpoint_path "${OUTDIR}" \
  --training_epochs 25101 \
  --stdout_interval 10 \
  --summary_interval 100 \
  --validation_interval 500 \
  --checkpoint_interval 500 \
  --freeze_step 0