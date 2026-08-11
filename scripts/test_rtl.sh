#!/usr/bin/env bash
set -euo pipefail

repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
build_dir="${repo_root}/build/rtl"
mkdir -p "${build_dir}"

iverilog -Wall -g2012 -s tb_dot_product_int8_comb \
  -o "${build_dir}/tb_m1.vvp" \
  "${repo_root}/rtl/dot_product_int8_comb.sv" \
  "${repo_root}/simulation/tb_dot_product_int8_comb.sv"
vvp "${build_dir}/tb_m1.vvp" | tee "${build_dir}/m1.log"
grep -F "M1 PASS" "${build_dir}/m1.log"

iverilog -Wall -g2012 -s tb_vectoraccel_m2 \
  -o "${build_dir}/tb_m2.vvp" \
  "${repo_root}/rtl/vectoraccel_m2.sv" \
  "${repo_root}/simulation/tb_vectoraccel_m2.sv"
vvp "${build_dir}/tb_m2.vvp" | tee "${build_dir}/m2.log"
grep -F \
  "M2 PASS: 1009 completed cases (1000 randomized) plus reset, busy/start, and consecutive checks" \
  "${build_dir}/m2.log"

echo "RTL CI: PASS"
