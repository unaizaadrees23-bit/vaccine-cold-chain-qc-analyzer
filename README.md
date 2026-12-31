# Vaccine Cold-Chain & Batch QC Analyzer

A lightweight Python script that translates standard laboratory quality-control (QC) workflows into automated **vaccine cold-chain and batch validation checks**. Built using only Python's standard library.

## What It Checks
- **Cold-Chain Temperature:** Flags storage excursions outside the standard `2.0°C – 8.0°C` range.
- **pH Stability:** Flags readings outside `6.5 – 7.5`.
- **Sterility Status:** Flags any batch not marked as `Pass`.
- **Endotoxin Levels:** Flags values exceeding `0.5 EU/mL`.

## How to Run
No external packages are required. Run:
```bash
python qc_analyzer.py
