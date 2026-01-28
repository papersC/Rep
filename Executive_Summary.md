# Executive Summary: MaaS ABM Calibration Analysis

**Date:** 2026-01-20  
**Analyst:** AI Agent  
**Project:** Calibration of Centralized vs Decentralized MaaS Agent-Based Models

---

## Objective

Calibrate two Multi-Agent Simulation (MaaS) Agent-Based Models to ensure they are **identical in all non-institutional aspects**, with differences attributable solely to system architecture (centralized vs. decentralized market clearing).

**Models Analyzed:**
- **Centralized:** `ABM_ETOP_framework` (https://github.com/Rebeccca2000/ABM_ETOP_framework.git)
- **Decentralized:** `maas_decentralised_with_market` (https://github.com/Rebeccca2000/maas_decentralised_with_market.git)

---

## Key Findings

### Current Status: ❌ SIGNIFICANT MISALIGNMENT

The two models currently have **major discrepancies** across nearly all categories:

| Category | Status | Severity | Priority |
|----------|--------|----------|----------|
| **A. Simulation Environment** | ❌ Mismatched | CRITICAL | P1 |
| **B. Demand Generation** | ❌ Mismatched | CRITICAL | P1 |
| **C. Mode & Service Availability** | ⚠️ Partially Matched | HIGH | P2 |
| **D. Agent Attributes** | ❌ Mismatched | CRITICAL | P1 |
| **E. Provider Attributes** | ❌ Mismatched | CRITICAL | P1 |
| **F. Decision Algorithms** | ⚠️ Partially Matched | HIGH | P2 |
| **G. Pricing Mechanics** | ⚠️ Partially Matched | MEDIUM | P3 |
| **M. Output Consistency** | ⚠️ Different Formats | MEDIUM | P3 |

---

## Critical Mismatches (Must Fix)

### 1. Simulation Environment
- **Grid Size:** 85×85 (Centralized) vs 25×25 (Decentralized) → **340% difference**
- **BPR Parameters:** α=0.03/β=1.5 vs α=0.15/β=4.0 → **Completely different congestion curves**
- **Background Traffic:** 120 vehicles vs 0 → **Missing congestion baseline**

### 2. Population & Demographics
- **Total Agents:** 130 vs 20 → **650% difference**
- **Income Distribution:** [0.5, 0.3, 0.2] vs [0.3, 0.5, 0.2] → **Inverted distribution**

### 3. Agent Behavior
- **Value of Time:** 5/10/20 vs 0.13/0.25/0.50 → **40× difference in scale**
- **ASC Values:** 0 vs -1,000,000 → **Extreme test values in decentralized**
- **Utility Coefficients:** Completely different structures

### 4. Provider Parameters
- **Uber Capacities:** 15/19 vs 50/30 → **2-3× difference**
- **Uber Prices:** 15.5/16.5 vs 1.2/1.0 → **13× difference**

### 5. Network Topology
- **Centralized:** Detailed 24-station network with 4 train lines, 6 bus routes
- **Decentralized:** Simplified 5-hub hub-and-spoke topology

### 6. Reproducibility
- **Random Seeds:** Not set in either model → **Results not reproducible**

---

## Impact Assessment

### If Not Fixed:
1. **Invalid Comparisons:** Cannot attribute differences to institutional design
2. **Misleading Results:** Different scales make outputs incomparable
3. **Policy Implications:** Wrong conclusions about centralized vs decentralized systems
4. **Academic Integrity:** Results would not be publishable

### Expected Differences After Calibration:
- **Market Clearing:** Centralized optimization vs decentralized price discovery
- **Information Structure:** Complete vs distributed information
- **Transaction Costs:** Negligible vs blockchain gas fees
- **Pricing Dynamics:** Algorithmic vs market-based

---

## Deliverables

### 1. **MaaS_ABM_Calibration_Report.md** (Main Report)
- Comprehensive analysis of all Table 1 categories
- Detailed comparison tables
- Code snippets for each mismatch
- Prioritized recommendations

### 2. **Calibration_Code_Fixes.md** (Implementation Guide)
- Ready-to-use code snippets
- 6 major fixes with complete implementations
- Configuration file templates
- Testing procedures

### 3. **Implementation_Checklist.md** (Step-by-Step Guide)
- 8 phases with 20+ steps
- Validation checkpoints
- Troubleshooting guide
- Success criteria

### 4. **validation_script.py** (Automated Validation)
- Compares outputs from both models
- Generates comparison plots
- Produces JSON validation report
- Pass/fail criteria

---

## Recommended Action Plan

### Phase 1: Foundation (Week 1) - CRITICAL
1. Create centralized configuration file
2. Set random seeds (RANDOM_SEED = 42)
3. Align grid size to 85×85
4. Align population to 130 commuters
5. Align demographic distributions

**Effort:** 8-12 hours  
**Impact:** Enables meaningful comparison

### Phase 2: Agent Behavior (Week 2) - CRITICAL
1. Fix VOT values (5/10/20)
2. Fix utility coefficients
3. Remove extreme ASC test values (-1,000,000 → 0)
4. Add penalty and affordability methods

**Effort:** 6-8 hours  
**Impact:** Ensures comparable decision-making

### Phase 3: Congestion Model (Week 2) - CRITICAL
1. Align BPR parameters (α=0.03, β=1.5)
2. Add background traffic (120 vehicles)
3. Implement time-varying traffic

**Effort:** 4-6 hours  
**Impact:** Ensures comparable travel times

### Phase 4: Providers (Week 3) - HIGH
1. Align fleet capacities
2. Align base prices
3. Add peak/off-peak PT pricing

**Effort:** 3-4 hours  
**Impact:** Ensures comparable service availability

### Phase 5: Network (Week 3-4) - MEDIUM
1. Import centralized PT network
2. Implement routing algorithm
3. Add transfer times

**Effort:** 8-12 hours  
**Impact:** Ensures comparable accessibility

### Phase 6: Validation (Week 4) - MEDIUM
1. Implement common output exporters
2. Run both models with identical seeds
3. Compare outputs
4. Document remaining differences

**Effort:** 4-6 hours  
**Impact:** Verifies calibration success

---

## Resource Requirements

### Development Time
- **Minimum:** 16-24 hours (focused implementation)
- **Recommended:** 30-40 hours (with testing and validation)
- **Conservative:** 40-60 hours (with documentation)

### Skills Required
- Python programming (intermediate)
- Agent-based modeling (Mesa framework)
- Understanding of utility theory and discrete choice models
- Git version control

### Tools Needed
- Python 3.8+
- Mesa, NumPy, Pandas, Matplotlib
- Git
- Text editor / IDE

---

## Success Metrics

### Quantitative Targets
- ✅ Mode shares within 10% (Total Variation Distance < 0.10)
- ✅ Average travel times within 10%
- ✅ Average prices within 10%
- ✅ Trip success rates within 5%
- ✅ All configuration parameters match exactly

### Qualitative Targets
- ✅ Identical agent initialization with same seed
- ✅ Comparable congestion patterns
- ✅ Comparable accessibility to PT
- ✅ Comparable equity outcomes across income groups

---

## Risk Assessment

### Low Risk
- Configuration parameter alignment
- Provider capacity/price updates
- Random seed implementation

### Medium Risk
- Utility coefficient restructuring (requires careful testing)
- BPR function replacement (affects all travel times)
- Demographic distribution changes (affects equity metrics)

### High Risk
- PT network replacement (complex, many dependencies)
- Routing algorithm implementation (computationally intensive)
- Output format changes (may break existing analysis code)

**Mitigation:** Follow phased approach, test after each change, maintain backups

---

## Conclusion

The two MaaS ABM models currently have **fundamental misalignments** that prevent valid comparison. However, all identified issues are **fixable** with systematic implementation of the provided code fixes.

**Estimated effort:** 4-5 weeks part-time or 1-2 weeks full-time

**Recommendation:** Proceed with calibration following the phased approach. Prioritize Critical (P1) fixes first, as these have the largest impact on model comparability.

**Expected outcome:** After calibration, the models will produce comparable results for all non-market-clearing aspects, enabling valid analysis of centralized vs. decentralized institutional designs.

---

## Next Steps

1. ✅ **Review deliverables** (this document + 3 supporting files)
2. ⏭️ **Approve action plan** and allocate resources
3. ⏭️ **Begin Phase 1** (Foundation setup)
4. ⏭️ **Implement fixes** following Implementation_Checklist.md
5. ⏭️ **Run validation** using validation_script.py
6. ⏭️ **Document results** and remaining architectural differences

---

**Contact:** For questions about this analysis or implementation support, refer to the detailed documentation in the accompanying files.

**Files Provided:**
1. `MaaS_ABM_Calibration_Report.md` - Detailed technical analysis
2. `Calibration_Code_Fixes.md` - Ready-to-use code implementations
3. `Implementation_Checklist.md` - Step-by-step implementation guide
4. `validation_script.py` - Automated validation tool
5. `Executive_Summary.md` - This document
