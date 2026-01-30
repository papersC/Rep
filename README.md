# MaaS ABM Calibration Project

## Multi-Agent Simulation for Mobility-as-a-Service: Centralized vs Decentralized Comparison

[![Status](https://img.shields.io/badge/Status-Ready%20for%20Research-brightgreen)]()
[![Validation](https://img.shields.io/badge/Validation-45%2F45%20Tests%20Passed-success)]()
[![Parameters](https://img.shields.io/badge/Parameters%20Aligned-28-blue)]()

---

## 📋 Overview

This project contains two calibrated Agent-Based Models (ABMs) for comparing **centralized** and **decentralized** Mobility-as-a-Service (MaaS) systems:

- **Centralized Model**: Traditional optimization-based market clearing
- **Decentralized Model**: Blockchain-based price discovery with NFT marketplace

Both models have been carefully calibrated to ensure identical non-institutional parameters, allowing valid comparison of institutional design differences.

---

## 🚀 Quick Start

### 1. Clone the Repository
```bash
git clone https://github.com/papersC/Rep.git
cd Rep
```

### 2. Install Dependencies
```bash
pip install mesa numpy pandas matplotlib python-docx
```

### 3. Run Centralized Model
```bash
cd ABM_ETOP_framework/MaaS-Centralised/spf_abm_analysis_separate
python abm_visualization.py
```

### 4. Run Decentralized Model
```bash
cd maas_decentralised_with_market/maas-decentralised/abm/agents

# Option A: Simulation mode (no blockchain required)
set SKIP_CHAIN_PROCESSING=1  # Windows
# export SKIP_CHAIN_PROCESSING=1  # Linux/Mac

python run_decentralized_model.py --steps 120 --commuters 130 --providers 20 --no-plots

# Option B: With blockchain (requires Hardhat)
# Terminal 1: npx hardhat node
# Terminal 2: python run_decentralized_model.py --steps 120 --commuters 130 --providers 20
```

### 5. Compare Results
```bash
python compare_model_outputs.py
```

---

## 📁 Project Structure

```
├── README.md                          # This file
├── START_HERE.md                      # Navigation hub
├── NEXT_STEPS_EXECUTION_GUIDE.md      # Detailed execution instructions
│
├── ABM_ETOP_framework/                # Centralized MaaS Model
│   └── MaaS-Centralised/
│       └── spf_abm_analysis_separate/
│           ├── database_01.py         # Configuration parameters
│           ├── agent_MaaS_03.py       # Agent definitions
│           └── abm_visualization.py   # Main runner
│
├── maas_decentralised_with_market/    # Decentralized MaaS Model
│   └── maas-decentralised/
│       ├── config.py                  # Aligned configuration
│       └── abm/agents/
│           ├── decentralized_abm_model.py
│           ├── decentralized_commuter.py
│           └── run_decentralized_model.py
│
├── PUBLICATION_PACKAGE/               # Complete deliverables
│   ├── 01_REPORTS/                    # DOCX reports
│   ├── 02_METHODOLOGY/                # Documentation
│   ├── 03_CODE/                       # Code files
│   └── 05_GUIDES/                     # Execution guides
│
├── compare_model_outputs.py           # Comparison analysis tool
├── comprehensive_validation_test.py   # Validation tests (45 tests)
└── validation_results.json            # Test results
```

---

## 📊 Calibration Summary

| Parameter | Centralized | Decentralized | Status |
|-----------|-------------|---------------|--------|
| Grid Size | 85×85 | 85×85 | ✅ Aligned |
| Population | 130 | 130 | ✅ Aligned |
| Simulation Steps | 120 | 120 | ✅ Aligned |
| Random Seed | 42 | 42 | ✅ Aligned |
| VOT (low/mid/high) | 5/10/20 | 5/10/20 | ✅ Aligned |
| BPR α | 0.03 | 0.03 | ✅ Aligned |
| BPR β | 1.5 | 1.5 | ✅ Aligned |
| Background Traffic | 120 | 120 | ✅ Aligned |
| Income Distribution | 50%/30%/20% | 50%/30%/20% | ✅ Aligned |

**Total: 28 parameters aligned across 6 categories**

---

## 📄 Reports

| Report | Description |
|--------|-------------|
| `MaaS_ABM_Final_Comprehensive_Report.docx` | Complete 30-35 page report |
| `MaaS_ABM_Calibration_Report.docx` | Original calibration analysis |
| `MaaS_ABM_Validation_Report.docx` | Validation results |

---

## 🧪 Validation

Run validation tests:
```bash
python comprehensive_validation_test.py
```

**Results:** 45/45 tests passed (100% success rate)

---

## 📈 Expected Outputs

After running both models:
- Mode share distributions (car, public transit, MaaS, bike, walk)
- Travel time statistics
- Price dynamics
- Trip success rates
- Agent welfare metrics

Use `compare_model_outputs.py` to generate:
- Total Variation Distance (TVD) for mode shares
- Statistical t-tests for travel times
- Comparison visualizations

---

## 🎓 Research Questions

This calibrated framework enables research on:
1. Does centralized optimization outperform decentralized price discovery?
2. What is the efficiency cost of information asymmetry?
3. How do blockchain transaction costs impact performance?
4. Which system better serves different income groups?

---

## 📚 Documentation

- **START_HERE.md** - Navigation hub
- **NEXT_STEPS_EXECUTION_GUIDE.md** - Step-by-step instructions
- **PROJECT_HANDOFF_COMPLETE.md** - Complete project overview
- **CALIBRATION_FIXES_APPLIED.md** - Detailed change log

---

## 🛠️ Requirements

- Python 3.8+
- Mesa (ABM framework)
- NumPy, Pandas, Matplotlib
- python-docx (for reports)
- Node.js + Hardhat (optional, for blockchain)

---

## 📝 License

This project is for academic research purposes.

---

## 👥 Contributors

MaaS ABM Calibration Project Team

---

## 📞 Support

See `NEXT_STEPS_EXECUTION_GUIDE.md` for troubleshooting or open an issue.

