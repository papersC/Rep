# MaaS ABM Calibration Package

**Version:** 1.0  
**Date:** 2026-01-20  
**Purpose:** Calibrate centralized and decentralized MaaS Agent-Based Models for valid comparison

---

## 📦 Package Contents

This calibration package contains everything needed to align two MaaS ABM models:

### 1. **Executive_Summary.md** 📊
- High-level overview of findings
- Impact assessment
- Resource requirements
- Success metrics
- **Start here** for project overview

### 2. **MaaS_ABM_Calibration_Report.md** 📋
- Comprehensive technical analysis
- Category-by-category comparison (A-M)
- Detailed mismatch descriptions
- Code snippets for each fix
- **Use this** for detailed understanding

### 3. **Calibration_Code_Fixes.md** 💻
- Ready-to-use code implementations
- 6 major fixes with complete code
- Configuration file templates
- Testing procedures
- **Use this** for implementation

### 4. **Implementation_Checklist.md** ✅
- Step-by-step implementation guide
- 8 phases, 20+ steps
- Validation checkpoints
- Troubleshooting guide
- **Use this** during implementation

### 5. **validation_script.py** 🧪
- Automated validation tool
- Compares model outputs
- Generates comparison plots
- Produces JSON validation report
- **Use this** to verify calibration

### 6. **Process Flow Diagrams** 📈
- Visual representation of calibration process
- Parameter comparison diagrams
- **Use these** for presentations

---

## 🚀 Quick Start

### For Project Managers:
1. Read **Executive_Summary.md**
2. Review resource requirements and timeline
3. Approve action plan
4. Assign developer resources

### For Developers:
1. Read **Executive_Summary.md** (overview)
2. Review **MaaS_ABM_Calibration_Report.md** (technical details)
3. Follow **Implementation_Checklist.md** (step-by-step)
4. Use **Calibration_Code_Fixes.md** (code snippets)
5. Run **validation_script.py** (verify results)

### For Researchers:
1. Read **MaaS_ABM_Calibration_Report.md** (full analysis)
2. Review parameter comparisons
3. Understand architectural differences
4. Use validation results for publication

---

## 📊 Key Findings Summary

### Current Status: ❌ SIGNIFICANT MISALIGNMENT

**Critical Issues:**
- Grid size: 340% difference (25×25 vs 85×85)
- Population: 650% difference (20 vs 130)
- Value of Time: 40× scale difference
- BPR congestion: 5× difference in α parameter
- ASC values: Extreme test values (-1,000,000 vs 0)
- Provider prices: 13× difference

**Impact:** Models currently produce incomparable results

**Solution:** Systematic calibration following provided fixes

---

## 🎯 Implementation Roadmap

### Phase 1: Foundation (Week 1) - CRITICAL
- Create configuration file
- Set random seeds
- Align grid size and population
- **Effort:** 8-12 hours

### Phase 2: Agent Behavior (Week 2) - CRITICAL
- Fix VOT and utility coefficients
- Remove extreme ASC values
- Add penalty methods
- **Effort:** 6-8 hours

### Phase 3: Congestion (Week 2) - CRITICAL
- Align BPR parameters
- Add background traffic
- **Effort:** 4-6 hours

### Phase 4: Providers (Week 3) - HIGH
- Align capacities and prices
- Add peak/off-peak pricing
- **Effort:** 3-4 hours

### Phase 5: Network (Week 3-4) - MEDIUM
- Import PT network
- Implement routing
- **Effort:** 8-12 hours

### Phase 6: Validation (Week 4) - MEDIUM
- Export common formats
- Run validation
- **Effort:** 4-6 hours

**Total Estimated Time:** 33-48 hours

---

## ✅ Success Criteria

### Quantitative:
- ✅ Mode shares within 10% (TVD < 0.10)
- ✅ Travel times within 10%
- ✅ Prices within 10%
- ✅ Success rates within 5%

### Qualitative:
- ✅ All configuration parameters match
- ✅ Identical agent initialization with same seed
- ✅ Comparable congestion patterns
- ✅ Comparable equity outcomes

---

## 🔧 Tools Required

### Software:
- Python 3.8+
- Mesa framework
- NumPy, Pandas, Matplotlib
- Git

### Skills:
- Python programming (intermediate)
- Agent-based modeling
- Discrete choice models
- Git version control

---

## 📁 File Organization

```
calibration_package/
├── README_Calibration_Package.md (this file)
├── Executive_Summary.md
├── MaaS_ABM_Calibration_Report.md
├── Calibration_Code_Fixes.md
├── Implementation_Checklist.md
├── validation_script.py
└── diagrams/
    ├── process_flow.png
    └── parameter_comparison.png
```

---

## 🚨 Important Notes

### Critical Warnings:
1. **Set random seeds FIRST** - Required for reproducibility
2. **Test after each phase** - Don't batch all changes
3. **Backup before changes** - Use Git branches
4. **Remove test code** - ASC values of -1,000,000 are test artifacts

### Common Pitfalls:
- Forgetting to import config in all files
- Not setting seeds before random operations
- Mixing up income distribution order
- Using wrong BPR parameters

---

## 📞 Support

### Questions About:
- **Project scope:** See Executive_Summary.md
- **Technical details:** See MaaS_ABM_Calibration_Report.md
- **Implementation:** See Implementation_Checklist.md
- **Code:** See Calibration_Code_Fixes.md
- **Validation:** See validation_script.py

### Troubleshooting:
See "Troubleshooting" section in Implementation_Checklist.md

---

## 📈 Expected Outcomes

### After Calibration:
1. **Comparable baseline behavior** across models
2. **Valid comparison** of institutional designs
3. **Publishable results** with clear attribution
4. **Reproducible experiments** with common seeds

### Remaining Differences (Intentional):
- Market clearing mechanism (centralized vs decentralized)
- Information structure (complete vs distributed)
- Transaction costs (negligible vs blockchain fees)
- Pricing dynamics (algorithmic vs market-based)

---

## 📝 Citation

If using this calibration package in research:

```
MaaS ABM Calibration Package (2026)
Calibration analysis for centralized vs decentralized MaaS agent-based models
Version 1.0, January 2026
```

---

## 🔄 Version History

- **v1.0** (2026-01-20): Initial calibration analysis
  - Comprehensive parameter comparison
  - 6 major code fixes
  - Validation script
  - Implementation checklist

---

## ⚖️ License

This calibration package is provided for research purposes. Please cite appropriately if used in publications.

---

## 🎓 Acknowledgments

Analysis based on:
- **Centralized Model:** ABM_ETOP_framework by Rebeccca2000
- **Decentralized Model:** maas_decentralised_with_market by Rebeccca2000

---

**Ready to begin? Start with Executive_Summary.md, then follow Implementation_Checklist.md!**
