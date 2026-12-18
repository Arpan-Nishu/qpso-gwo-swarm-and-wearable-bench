# QPSO-GWO Swarm, 8-Agent Causal DAG, Wearable Bench & 130 nm ASIC

[![License: MIT](https://img.shields.io/badge/License-MIT-1B365D.svg)](LICENSE)
[![CI](https://github.com/Arpan-Nishu/qpso-gwo-swarm-and-wearable-bench/actions/workflows/ci.yml/badge.svg)](https://github.com/Arpan-Nishu/qpso-gwo-swarm-and-wearable-bench/actions/workflows/ci.yml)
[![Zenodo DOI](https://img.shields.io/badge/Zenodo%20DOI-pending%20v1.0.0-475569.svg)](.zenodo.json)

Multi-objective hardware/botanical optimization, inference-time causal graph auditing, fabrication-ready wearable orthosis computer-aided design (CAD), `ESP32-C3` firmware, and a `130 nm` biomedical Application-Specific Integrated Circuit (ASIC) layout.

## Contents & Verified Metrics
- **`swarm_dag/03_Ultra_Advanced_Swarm_and_GraphEng_Engine.py` (`Class [S]`, `seed = 2026`):** Hybrid Quantum-Behaved Particle Swarm / Grey Wolf Optimization (`146` Pareto solutions: `3.95 mW`, `318.47 h`, `0.085%` LoRaWAN, `0.8837` sensitivity, `0` violations; `8` botanical leads across `7` scaffolds) + 8-agent directed acyclic graph (`4/4` fault pruning, `0` `P2 -> P1` causal leaks).
- **`hardware_bench/` (`Class [C]`):** Watertight binary stereolithography (STL) wrist orthosis (`10,976` triangles, `0` bad edges, `84.93 g` PLA), `ESP32-C3` + `INA219` firmware (`tinyml_model_int8.h`), bill of materials (`INR 3,250`), and serial audit logger.
- **`asic_130nm/ra_soc_v3_micro_130nm.gds` (`Class [C]`):** Verified Calma GDSII layout (`154,540` bytes, magic `0x0006 0x0002`).
- Physical wear-testing and human bench validation remain pending (`Class [B]`).

## Quick Verification
```bash
python3 tests/run_ci_test.py
```

## Citation & License
MIT License (`LICENSE`). Cite using [`CITATION.cff`](CITATION.cff).
