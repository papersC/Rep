# MaaS ABM Calibration Implementation Checklist

This checklist provides a step-by-step guide to implementing all calibration fixes.

---

## Phase 1: Foundation Setup (Priority: CRITICAL)

### Step 1.1: Create Configuration File
- [ ] Create `maas_decentralised_with_market/maas-decentralised/config.py`
- [ ] Copy all parameters from `Calibration_Code_Fixes.md` Fix 1
- [ ] Verify all imports work correctly
- [ ] Test: `python -c "from config import *; print(GRID_WIDTH, NUM_COMMUTERS)"`
- [ ] Expected output: `85 130`

### Step 1.2: Create PT Network Data File
- [ ] Create `maas_decentralised_with_market/maas-decentralised/abm/agents/pt_network_data.py`
- [ ] Copy station, route, and transfer data from `Calibration_Code_Fixes.md` Fix 5
- [ ] Test: `python -c "from pt_network_data import stations; print(len(stations['train']))"`
- [ ] Expected output: `24` (24 train stations)

### Step 1.3: Update Model Initialization
- [ ] Open `decentralized_abm_model.py`
- [ ] Add config imports at top of file
- [ ] Update `__init__` signature to use config defaults
- [ ] Add random seed initialization (CRITICAL!)
- [ ] Test: Run model and verify grid size is 85×85

**Validation:**
```bash
cd maas_decentralised_with_market/maas-decentralised
python -c "from abm.agents.decentralized_abm_model import DecentralizedMaaSModel; m = DecentralizedMaaSModel(); print(f'Grid: {m.grid.width}x{m.grid.height}')"
```
Expected: `Grid: 85x85`

---

## Phase 2: Agent Behavior Calibration (Priority: CRITICAL)

### Step 2.1: Update Commuter Utility Coefficients
- [ ] Open `decentralized_commuter.py`
- [ ] Replace `_initialize_utility_coefficients` method (lines 100-148)
- [ ] Use code from `Calibration_Code_Fixes.md` Fix 3
- [ ] Verify ASC values are 0 (not -1000000!)
- [ ] Test: Create commuter and print coefficients

**Validation:**
```python
from abm.agents.decentralized_commuter import DecentralizedCommuter
# Create test commuter
c = DecentralizedCommuter(unique_id=1, model=None, income_level='high')
coeffs = c._initialize_utility_coefficients()
print(f"ASC Car: {coeffs['asc_car']}")  # Should be 0, not -1000000
print(f"ASC Bundle: {coeffs['asc_bundle']}")  # Should be 8
```

### Step 2.2: Update Value of Time
- [ ] In `decentralized_commuter.py`, update VOT initialization
- [ ] Change from `{'high': 0.50, 'middle': 0.25, 'low': 0.13}`
- [ ] To `{'high': 20, 'middle': 10, 'low': 5}`
- [ ] Remove duplicate `self.vot` assignment (line 102)
- [ ] Test: Print VOT for each income level

**Validation:**
```python
from config import VALUE_OF_TIME
print(VALUE_OF_TIME)  # Should be {'low': 5, 'middle': 10, 'high': 20}
```

### Step 2.3: Add Penalty and Affordability Methods
- [ ] Add `calculate_penalty` method to `DecentralizedCommuter`
- [ ] Add `calculate_affordability_adjustment` method
- [ ] Add `get_value_of_time` method with flexibility
- [ ] Test: Call methods with test data

---

## Phase 3: Congestion Model Calibration (Priority: CRITICAL)

### Step 3.1: Update BPR Function
- [ ] Open `decentralized_abm_model.py`
- [ ] Replace `calculate_bpr_time` method (around line 640)
- [ ] Use code from `Calibration_Code_Fixes.md` Fix 4
- [ ] Change α from 0.15 to 0.03
- [ ] Change β from 4.0 to 1.5
- [ ] Add background traffic (120 vehicles)

**Validation:**
```python
# Test BPR calculation
from config import CONGESTION_ALPHA, CONGESTION_BETA
print(f"BPR α: {CONGESTION_ALPHA}, β: {CONGESTION_BETA}")
# Should be: BPR α: 0.03, β: 1.5
```

### Step 3.2: Add Background Traffic
- [ ] Add `insert_background_traffic` method to model
- [ ] Add `count_active_car_trips` method
- [ ] Call `insert_background_traffic` in `step()` method
- [ ] Test: Run simulation and verify traffic is inserted

---

## Phase 4: Provider Calibration (Priority: HIGH)

### Step 4.1: Update Provider Capacities
- [ ] In `decentralized_abm_model.py` `__init__`
- [ ] Change `uber_like1_capacity` from 50 to 15
- [ ] Change `uber_like2_capacity` from 30 to 19
- [ ] Change `bike_share2_capacity` from 8 to 12
- [ ] Test: Print provider capacities after initialization

### Step 4.2: Update Provider Prices
- [ ] Change `uber_like1_price` from 1.2 to 15.5
- [ ] Change `uber_like2_price` from 1.0 to 16.5
- [ ] Change `bike_share1_price` from 0.5 to 2.5
- [ ] Change `bike_share2_price` from 0.4 to 3.0
- [ ] Test: Print provider prices

### Step 4.3: Add Peak/Off-Peak PT Pricing
- [ ] Open `decentralized_provider.py`
- [ ] Add `get_current_fare` method
- [ ] Implement peak/off-peak logic
- [ ] Bus: 2.4 (peak) / 2.0 (off-peak)
- [ ] Train: 3.0 (peak) / 2.6 (off-peak)
- [ ] Test: Call method at different times

---

## Phase 5: Population & Demographics (Priority: HIGH)

### Step 5.1: Update Population Size
- [ ] In `decentralized_abm_model.py` `__init__`
- [ ] Change default `num_commuters` from 20 to 130
- [ ] In `run_decentralized_model.py`
- [ ] Change default from 20 to 130
- [ ] Test: Run and verify 130 commuters created

### Step 5.2: Update Income Distribution
- [ ] Change `income_weights` from [0.3, 0.5, 0.2] to [0.5, 0.3, 0.2]
- [ ] Test: Count commuters by income level
- [ ] Expected: ~65 low, ~39 middle, ~26 high

### Step 5.3: Update Other Demographics
- [ ] Change `health_weights` from [0.8, 0.2] to [0.9, 0.1]
- [ ] Change `payment_weights` from [0.7, 0.3] to [0.8, 0.2]
- [ ] Change `disability_weights` from [0.1, 0.9] to [0.2, 0.8]
- [ ] Change `tech_access_weights` from [0.85, 0.15] to [0.95, 0.05]
- [ ] Update `age_distribution` to match centralized
- [ ] Test: Print demographic distributions

---

## Phase 6: Simulation Parameters (Priority: HIGH)

### Step 6.1: Update Simulation Steps
- [ ] In `run_decentralized_model.py`
- [ ] Change default `steps` from 100 to 120
- [ ] Test: Run simulation and verify it runs for 120 steps

### Step 6.2: Set Random Seeds
- [ ] Verify `random.seed(42)` is called in model `__init__`
- [ ] Verify `np.random.seed(42)` is called
- [ ] Test: Run twice and verify identical results

---

## Phase 7: Public Transport Network (Priority: MEDIUM)

### Step 7.1: Import PT Network
- [ ] In `decentralized_abm_model.py`
- [ ] Import `stations`, `routes`, `transfers` from `pt_network_data`
- [ ] Replace hub-spoke topology with imported network
- [ ] Update `_create_public_transport_providers` method
- [ ] Test: Print number of stations and routes

### Step 7.2: Implement Routing Algorithm
- [ ] Add `find_optimal_route` method to model
- [ ] Implement Dijkstra-like algorithm
- [ ] Add transfer time handling
- [ ] Test: Find route between two stations

---

## Phase 8: Output & Validation (Priority: MEDIUM)

### Step 8.1: Add Common Export Functions
- [ ] Create `common_outputs.py` in both repos
- [ ] Implement `export_trip_level_data`
- [ ] Implement `export_agent_level_data`
- [ ] Implement `export_system_level_data`
- [ ] Test: Run and export data

### Step 8.2: Run Validation
- [ ] Run centralized model with seed=42
- [ ] Export centralized outputs
- [ ] Run decentralized model with seed=42
- [ ] Export decentralized outputs
- [ ] Run `validation_script.py`
- [ ] Review validation report

---

## Final Validation Checklist

### Configuration Alignment
- [ ] Grid size: 85×85 ✓
- [ ] Population: 130 ✓
- [ ] Simulation steps: 120 ✓
- [ ] Random seed: 42 ✓

### Behavioral Parameters
- [ ] VOT: 5/10/20 ✓
- [ ] Beta coefficients match ✓
- [ ] ASC values: 0 (not -1000000) ✓
- [ ] Penalty coefficients match ✓

### Congestion Model
- [ ] BPR α: 0.03 ✓
- [ ] BPR β: 1.5 ✓
- [ ] Background traffic: 120 ✓

### Provider Parameters
- [ ] Uber capacities: 15/19 ✓
- [ ] Uber prices: 15.5/16.5 ✓
- [ ] Bike prices: 2.5/3.0 ✓
- [ ] PT peak/off-peak pricing ✓

### Demographics
- [ ] Income: [0.5, 0.3, 0.2] ✓
- [ ] Health: [0.9, 0.1] ✓
- [ ] Payment: [0.8, 0.2] ✓
- [ ] Disability: [0.2, 0.8] ✓
- [ ] Tech access: [0.95, 0.05] ✓
- [ ] Age distribution matches ✓

### Output Validation
- [ ] Mode shares within 10% ✓
- [ ] Travel times within 10% ✓
- [ ] Prices within 10% ✓
- [ ] Success rates within 5% ✓

---

## Troubleshooting

### Issue: Import errors
**Solution:** Ensure all paths are correct and `__init__.py` files exist

### Issue: Different results with same seed
**Solution:** Verify seeds are set BEFORE any random operations

### Issue: Mode shares very different
**Solution:** Check ASC values - should be 0, not -1000000

### Issue: Travel times very different
**Solution:** Check BPR parameters and background traffic

---

## Estimated Time

- Phase 1: 2-3 hours
- Phase 2: 3-4 hours
- Phase 3: 2-3 hours
- Phase 4: 1-2 hours
- Phase 5: 1-2 hours
- Phase 6: 1 hour
- Phase 7: 4-6 hours (most complex)
- Phase 8: 2-3 hours

**Total: 16-24 hours of development time**

---

## Success Criteria

✅ All parameters match between models  
✅ Random seed produces identical agent initialization  
✅ Mode shares within 10% difference  
✅ Travel times within 10% difference  
✅ Prices within 10% difference  
✅ Validation script passes  

**When complete, models should be identical in all non-institutional aspects!**
