# Context-Aware Cloud Resource Scheduler (Research Prototype)

## Overview
This project explores context-aware scheduling for cloud/edge systems under dynamic workloads using forecasting + bandit optimization.

---

## Research Problem
How to optimize scheduling decisions under:
- Time-varying workloads
- Resource contention (CPU/MEM/IO)
- Uncertain demand patterns

---

## Methods
Baseline: heuristic weighted scheduler  
Proposed: forecasting + contextual bandit

---

## Structure
src/, experiments/, docs/, tests/

---

## Quick Start
pip install -r requirements.txt  
python experiments/run_experiment.py

---

## Disclaimer
Research prototype only.
