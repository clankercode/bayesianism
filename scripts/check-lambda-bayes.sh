#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

python3 lambda-bayes/checks/mercury_case_checks.py
python3 lambda-bayes/checks/phlogiston_case_checks.py
python3 lambda-bayes/checks/phlogiston_sequential_checks.py
python3 lambda-bayes/checks/eddington_case_checks.py
python3 lambda-bayes/checks/eddington_sequential_checks.py
python3 lambda-bayes/checks/compare_cases.py
python3 lambda-bayes/checks/galaxy_rotation_boundaries.py
python3 lambda-bayes/checks/galaxy_rotation_steelmanned_splits.py
python3 lambda-bayes/checks/galaxy_rotation_batch_invariance.py
python3 lambda-bayes/checks/galaxy_rotation_sweep.py
python3 lambda-bayes/checks/galaxy_rotation_trace_demo.py
python3 lambda-bayes/checks/split_discipline_checks.py
python3 lambda-bayes/checks/split_discipline_demo.py
python3 lambda-bayes/checks/split_discipline_sweep.py
