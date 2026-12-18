#!/usr/bin/env python3
"""CI verification for qpso-gwo-swarm-and-wearable-bench."""
import collections, json, py_compile, struct, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def has_deps() -> bool:
    for m in ("numpy", "scipy", "networkx"):
        if subprocess.run([sys.executable, "-c", f"import {m}"], capture_output=True).returncode != 0:
            return False
    return True

def main():
    py_files = sorted(ROOT.rglob("*.py"))
    for p in py_files:
        py_compile.compile(str(p), doraise=True)
    print(f"[OK] py_compile passed on {len(py_files)} Python files")

    stl_p = ROOT / "hardware_bench" / "dorsal_relief_wrist_orthosis_parametric.stl"
    with open(stl_p, "rb") as f:
        f.read(80)
        ntri = struct.unpack("<I", f.read(4))[0]
        edges = collections.Counter()
        for _ in range(ntri):
            data = struct.unpack("<12fH", f.read(50))
            vs = [tuple(round(c, 3) for c in data[3 + 3 * k : 6 + 3 * k]) for k in range(3)]
            for a, b in ((0, 1), (1, 2), (2, 0)):
                edges[tuple(sorted((vs[a], vs[b])))] += 1
    bad = sum(1 for c in edges.values() if c != 2)
    assert bad == 0 and ntri > 1000
    print(f"[OK] Watertight STL verified ({ntri} triangles, 0 bad edges)")

    gds_p = ROOT / "asic_130nm" / "ra_soc_v3_micro_130nm.gds"
    hdr = gds_p.read_bytes()[:4]
    assert hdr == b"\x00\x06\x00\x02", f"Unexpected GDSII magic: {hdr.hex()}"
    print(f"[OK] Calma GDSII magic verified ({gds_p.stat().st_size:,} bytes)")

    bench_py = ROOT / "hardware_bench" / "bench_serial_logger_and_audit.py"
    with tempfile.TemporaryDirectory() as td:
        subprocess.run([sys.executable, str(bench_py), "--self-test", "--out", td], check=True, stdout=subprocess.DEVNULL)
        rep = json.loads((Path(td) / "bench_verification_report.json").read_text(encoding="utf-8"))
        assert rep["all_passed"]
    print("[OK] ESP32-C3 bench serial logger self-test passed")

    if has_deps():
        subprocess.run([sys.executable, str(ROOT / "swarm_dag" / "03_Ultra_Advanced_Swarm_and_GraphEng_Engine.py")], check=True, stdout=subprocess.DEVNULL)
        res = json.loads((ROOT / "swarm_dag" / "outputs" / "swarm_grapheng_results.json").read_text(encoding="utf-8"))
        print(f"[OK] QPSO-GWO & 8-Agent DAG executed cleanly (keys={list(res.keys())})")

if __name__ == "__main__":
    main()
