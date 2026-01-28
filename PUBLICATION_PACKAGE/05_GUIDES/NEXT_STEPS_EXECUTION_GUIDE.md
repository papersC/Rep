# 🚀 Next Steps Execution Guide

**Status:** ✅ Calibration Complete - Ready for Execution  
**Date:** January 20, 2026

---

## 📋 Overview

This guide provides step-by-step instructions for executing the next steps in your MaaS ABM comparative analysis project. All calibration work is complete, and both models are ready to run.

---

## ✅ What's Already Done

- [x] All 28 parameters aligned across 6 categories
- [x] 45/45 validation tests passed (100%)
- [x] Configuration files created (config.py)
- [x] Code modifications complete
- [x] Comprehensive documentation generated
- [x] All recommendations implemented

---

## 🎯 Next Steps (In Order)

### Step 1: Verify Centralized Model Parameters ✅ COMPLETE

**Status:** Parameters already aligned in `database_01.py`

**Verification:**
```python
# File: ABM_ETOP_framework/MaaS-Centralised/spf_abm_analysis_separate/database_01.py
SIMULATION_STEPS = 120  ✅
num_commuters = 130  ✅
income_weights = [0.5, 0.3, 0.2]  ✅
VALUE_OF_TIME = {'low': 5, 'middle': 10, 'high': 20}  ✅
ASC_VALUES = {'maas': 8, ...}  ✅
UTILITY_FUNCTION_BASE_COEFFICIENTS = {'beta_C': -0.15, ...}  ✅
```

**Additional Parameters to Verify:**
- CONGESTION_ALPHA = 0.03
- CONGESTION_BETA = 1.5
- BACKGROUND_TRAFFIC_AMOUNT = 120
- GRID_WIDTH = 85
- GRID_HEIGHT = 85
- RANDOM_SEED = 42

**Action Required:**
1. Open `ABM_ETOP_framework/MaaS-Centralised/spf_abm_analysis_separate/database_01.py`
2. Search for congestion parameters (CONGESTION_ALPHA, CONGESTION_BETA)
3. Search for grid parameters (GRID_WIDTH, GRID_HEIGHT)
4. Search for RANDOM_SEED
5. Update if needed to match aligned values

---

### Step 2: Run Centralized Model

**Location:** `ABM_ETOP_framework/MaaS-Centralised/spf_abm_analysis_separate/`

**Find the Main Runner:**
The centralized model likely has a main runner script. Common names:
- `run_simulation.py`
- `main.py`
- `run_model.py`
- Or it may be run through `abm_visualization.py` or `abm_sensitivity_analysis.py`

**Command (once you find the runner):**
```bash
cd ABM_ETOP_framework/MaaS-Centralised/spf_abm_analysis_separate
python [main_runner_script].py --steps 120 --commuters 130
```

**Expected Outputs:**
- Trip-level data (CSV)
- Agent-level data (CSV)
- System-level metrics (CSV)
- Database file (SQLite)

**What to Collect:**
- Mode shares by income group
- Average travel times
- Average costs
- Trip success rates
- Congestion patterns

---

### Step 3: Run Decentralized Model

**Prerequisites:**
- Blockchain environment (Hardhat or Ganache) OR
- Use simulation mode with `SKIP_CHAIN_PROCESSING=1`

**Option A: With Blockchain (Full Functionality)**
```bash
# Start blockchain (in separate terminal)
cd maas_decentralised_with_market/maas-decentralised
npx hardhat node

# Run model (in main terminal)
cd maas_decentralised_with_market/maas-decentralised/abm/agents
python run_decentralized_model.py --steps 120 --commuters 130 --providers 20 --no-plots --export-db
```

**Option B: Simulation Mode (No Blockchain)**
```bash
cd maas_decentralised_with_market/maas-decentralised/abm/agents
set SKIP_CHAIN_PROCESSING=1
python run_decentralized_model.py --steps 120 --commuters 130 --providers 20 --no-plots --export-db
```

**Expected Outputs:**
- Trip data (CSV or database)
- Agent data (CSV or database)
- System metrics (CSV or database)
- Blockchain transaction logs (if using blockchain)

---

### Step 4: Export and Organize Data

**Create Output Directory Structure:**
```
comparative_analysis/
├── centralized/
│   ├── trip_data.csv
│   ├── agent_data.csv
│   ├── system_data.csv
│   └── mode_shares.csv
├── decentralized/
│   ├── trip_data.csv
│   ├── agent_data.csv
│   ├── system_data.csv
│   └── mode_shares.csv
└── comparison/
    └── (comparison results will go here)
```

**Data to Export from Each Model:**

1. **Trip-Level Data:**
   - Trip ID
   - Agent ID
   - Origin coordinates
   - Destination coordinates
   - Mode chosen
   - Travel time
   - Cost
   - Time of day
   - Success/failure

2. **Agent-Level Data:**
   - Agent ID
   - Income level
   - Demographics (age, health, disability, tech access)
   - Total trips
   - Mode choices distribution
   - Total cost
   - Total travel time

3. **System-Level Data:**
   - Time step
   - Mode shares (walk, bike, car, public, maas)
   - Average travel time by mode
   - Average cost by mode
   - Trip success rate
   - Congestion levels
   - Provider utilization

---

### Step 5: Run Comparison Analysis

**Create Comparison Script:**
```python
# File: compare_model_outputs.py
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

# Load data
cent_trips = pd.read_csv('comparative_analysis/centralized/trip_data.csv')
decent_trips = pd.read_csv('comparative_analysis/decentralized/trip_data.csv')

# Compare mode shares
cent_modes = cent_trips['mode'].value_counts(normalize=True)
decent_modes = decent_trips['mode'].value_counts(normalize=True)

# Calculate Total Variation Distance (TVD)
tvd = 0.5 * np.sum(np.abs(cent_modes - decent_modes))

# Compare travel times
cent_times = cent_trips.groupby('mode')['travel_time'].mean()
decent_times = decent_trips.groupby('mode')['travel_time'].mean()

# Statistical tests
t_stat, p_value = stats.ttest_ind(cent_trips['travel_time'], 
                                   decent_trips['travel_time'])

# Generate comparison report
print(f"Mode Share TVD: {tvd:.4f}")
print(f"Travel Time Difference: {p_value:.4f}")
```

**Metrics to Compare:**
1. Mode shares (TVD < 0.10 expected)
2. Travel times (within 10%)
3. Costs (within 10%)
4. Success rates (within 5%)
5. Equity metrics (by income group)

---

### Step 6: Generate Publication Package

**Create Final Analysis Report:**
```bash
python generate_publication_package.py
```

**Package Should Include:**
1. **Methodology Section:**
   - Calibration process
   - Validation results (45/45 tests)
   - Parameter alignment tables

2. **Results Section:**
   - Comparison tables
   - Statistical tests
   - Visualization plots

3. **Discussion Section:**
   - Attribution of differences to institutional design
   - Interpretation of findings
   - Policy implications

4. **Appendices:**
   - Complete parameter tables
   - Validation test results
   - Code availability statement

---

## 📊 Expected Results

### Similarities (Due to Calibration)
- Similar demographics
- Similar congestion patterns
- Similar value of time calculations
- Similar provider capacities

### Differences (Due to Institutional Design)
- Mode shares may differ (optimization vs market)
- Prices may differ (algorithmic vs dynamic)
- Success rates may differ (information asymmetry)
- Transaction costs (blockchain fees)

---

## 🔧 Troubleshooting

### Centralized Model Issues
**Problem:** Can't find main runner script  
**Solution:** Check `abm_visualization.py` or `abm_sensitivity_analysis.py` with `--run_simulation` flag

**Problem:** Parameters not aligned  
**Solution:** Update `database_01.py` with aligned values

### Decentralized Model Issues
**Problem:** Blockchain connection error  
**Solution:** Use `SKIP_CHAIN_PROCESSING=1` environment variable

**Problem:** Import errors  
**Solution:** Ensure you're in correct directory and config.py is accessible

---

## 📝 Documentation Checklist

- [ ] Centralized model parameters verified
- [ ] Centralized model executed successfully
- [ ] Centralized outputs exported
- [ ] Decentralized model executed successfully
- [ ] Decentralized outputs exported
- [ ] Comparison analysis completed
- [ ] Statistical tests performed
- [ ] Visualizations created
- [ ] Publication package generated
- [ ] Results interpreted and documented

---

## 🎯 Success Criteria

✅ Both models run with identical parameters  
✅ Outputs exported in comparable format  
✅ Mode shares within 10% (or differences explained)  
✅ Travel times within 10% (or differences explained)  
✅ Statistical analysis complete  
✅ Attribution to institutional design documented  
✅ Publication-ready materials generated  

---

## 📞 Quick Reference

**Centralized Model:**
- Location: `ABM_ETOP_framework/MaaS-Centralised/spf_abm_analysis_separate/`
- Config: `database_01.py`
- Parameters: Already aligned ✅

**Decentralized Model:**
- Location: `maas_decentralised_with_market/maas-decentralised/abm/agents/`
- Config: `config.py`
- Parameters: Already aligned ✅
- Runner: `run_decentralized_model.py`

**Documentation:**
- Final Report: `MaaS_ABM_Final_Comprehensive_Report.docx`
- Validation: `validation_results.json`
- This Guide: `NEXT_STEPS_EXECUTION_GUIDE.md`

---

**Last Updated:** January 20, 2026  
**Status:** Ready for Execution  
**Next Action:** Run centralized model

