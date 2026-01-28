# ✅ Calibration Fixes Applied - Summary

**Date:** January 20, 2026  
**Status:** COMPLETE  
**Repository:** maas_decentralised_with_market/maas-decentralised

---

## 🎯 Objective

Align the decentralized MaaS ABM model with the centralized model to ensure identical non-institutional parameters for valid comparative analysis.

---

## 📝 Files Modified

### 1. **config.py** (NEW FILE)
**Location:** `maas_decentralised_with_market/maas-decentralised/config.py`

**Purpose:** Centralized configuration file with all aligned parameters

**Key Parameters Set:**
- `RANDOM_SEED = 42` (for reproducibility)
- `SIMULATION_STEPS = 120` (changed from 100)
- `GRID_WIDTH = 85, GRID_HEIGHT = 85` (changed from 25×25)
- `NUM_COMMUTERS = 130` (changed from 20)
- `INCOME_WEIGHTS = [0.5, 0.3, 0.2]` (changed from [0.3, 0.5, 0.2])
- `VALUE_OF_TIME = {'low': 5, 'middle': 10, 'high': 20}` (changed from 0.13/0.25/0.50)
- `ASC_VALUES = {'walk': 0, 'bike': 0, 'car': 0, ...}` (removed extreme test values)
- `CONGESTION_ALPHA = 0.03` (changed from 0.15)
- `CONGESTION_BETA = 1.5` (changed from 4.0)
- `BACKGROUND_TRAFFIC_AMOUNT = 120` (new)
- `UBER_LIKE1_CAPACITY = 15, UBER_LIKE1_PRICE = 15.5` (changed from 50, 1.2)
- `UBER_LIKE2_CAPACITY = 19, UBER_LIKE2_PRICE = 16.5` (changed from 30, 1.0)
- `BIKE_SHARE1_PRICE = 2.5, BIKE_SHARE2_PRICE = 3.0` (changed from 0.5, 0.4)

---

### 2. **decentralized_abm_model.py** (MODIFIED)
**Location:** `maas_decentralised_with_market/maas-decentralised/abm/agents/decentralized_abm_model.py`

**Changes Made:**

#### A. Added Config Import (Lines 1-49)
```python
# Import configuration parameters
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../..'))
try:
    from config import *
except ImportError:
    # Fallback to defaults if config not found
    RANDOM_SEED = 42
    GRID_WIDTH = 85
    # ... etc
```

#### B. Updated __init__ Defaults (Lines 56-81)
- Changed all default parameter values to use config constants
- Grid: `grid_width=GRID_WIDTH` (85 instead of 25)
- Grid: `grid_height=GRID_HEIGHT` (85 instead of 25)
- Population: `num_commuters=NUM_COMMUTERS` (130 instead of 20)
- Income: `income_weights=INCOME_WEIGHTS` ([0.5, 0.3, 0.2] instead of [0.3, 0.5, 0.2])
- Health: `health_weights=HEALTH_WEIGHTS` ([0.9, 0.1] instead of [0.8, 0.2])
- Payment: `payment_weights=PAYMENT_WEIGHTS` ([0.8, 0.2] instead of [0.7, 0.3])
- Disability: `disability_weights=DISABILITY_WEIGHTS` ([0.2, 0.8] instead of [0.1, 0.9])
- Tech: `tech_access_weights=TECH_ACCESS_WEIGHTS` ([0.95, 0.05] instead of [0.85, 0.15])
- Uber1: `uber_like1_capacity=15, uber_like1_price=15.5` (from 50, 1.2)
- Uber2: `uber_like2_capacity=19, uber_like2_price=16.5` (from 30, 1.0)
- Bike1: `bike_share1_price=2.5` (from 0.5)
- Bike2: `bike_share2_capacity=12, bike_share2_price=3.0` (from 8, 0.4)

#### C. Added Random Seed Initialization (Lines 102-114)
```python
# SET RANDOM SEEDS FIRST - CRITICAL FOR REPRODUCIBILITY
random.seed(RANDOM_SEED)
np.random.seed(RANDOM_SEED)

self.logger.info(f"🎲 Random seed set to: {RANDOM_SEED}")
self.logger.info(f"📊 Grid size: {grid_width}×{grid_height}, Commuters: {num_commuters}")
```

#### D. Updated BPR Congestion Function (Lines 674-743)
**Old Implementation:**
- `alpha = 0.15, beta = 4.0`
- Only applied during peak hours
- Dynamic capacity based on commuters

**New Implementation:**
- `alpha = CONGESTION_ALPHA (0.03), beta = CONGESTION_BETA (1.5)`
- Applied at all times
- Fixed capacity = 10
- Includes background traffic
- Matches centralized model's `calculate_congested_travel_time`

**New Methods Added:**
- `count_active_car_trips()` - Count active car trips for volume
- `insert_background_traffic()` - Time-varying background traffic

#### E. Updated step() Function (Lines 782-797)
Added background traffic insertion:
```python
# Insert background traffic to match centralized model
self.insert_background_traffic()
```

---

### 3. **decentralized_commuter.py** (MODIFIED)
**Location:** `maas_decentralised_with_market/maas-decentralised/abm/agents/decentralized_commuter.py`

**Changes Made:**

#### A. Added Config Import (Lines 1-19)
```python
# Import configuration parameters
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../..'))
try:
    from config import VALUE_OF_TIME, ASC_VALUES, UTILITY_FUNCTION_BASE_COEFFICIENTS
except ImportError:
    # Fallback to aligned defaults
    VALUE_OF_TIME = {'low': 5, 'middle': 10, 'high': 20}
    ASC_VALUES = {...}
    UTILITY_FUNCTION_BASE_COEFFICIENTS = {...}
```

#### B. Updated Value of Time (Lines 58-61)
**Old:** `self.base_vot = {'high': 0.50, 'middle': 0.25, 'low': 0.13}.get(income_level, 0.25)`  
**New:** `self.base_vot = VALUE_OF_TIME.get(income_level, 10)`  
**Result:** VOT now: {'low': 5, 'middle': 10, 'high': 20} (40× increase)

#### C. Completely Rewrote _initialize_utility_coefficients() (Lines 113-174)
**Old Implementation:**
- Extreme test values: `asc_car = -1000000.0`
- Extreme test values: `asc_bike = -1000000.0`
- Extreme test values: `asc_bus = +2000000.0`
- Extreme test values: `asc_train = +2000000.0`
- Random Gaussian noise added to all coefficients

**New Implementation:**
- Uses `UTILITY_FUNCTION_BASE_COEFFICIENTS` from config
- Realistic ASC values from config (all 0 except maas=8)
- Income-specific adjustments matching centralized logic
- No random noise (deterministic with seed)
- Matches `agent_commuter_03.py` from centralized model

**Key Changes:**
- `beta_C = -0.15` (cost coefficient)
- `beta_T = -0.09` (time coefficient)
- `beta_W = -0.04` (walk coefficient)
- `asc_car = 0` (not -1000000!)
- `asc_bike = 0` (not -1000000!)
- `asc_bus = 0` (not +2000000!)
- `asc_train = 0` (not +2000000!)
- `asc_bundle = 8` (MaaS preference)

---

### 4. **run_decentralized_model.py** (MODIFIED)
**Location:** `maas_decentralised_with_market/maas-decentralised/abm/agents/run_decentralized_model.py`

**Changes Made:**

#### A. Added Config Import (Lines 4-38)
```python
# Import configuration parameters
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../..'))
try:
    from config import SIMULATION_STEPS, NUM_COMMUTERS, GRID_WIDTH, GRID_HEIGHT
except ImportError:
    SIMULATION_STEPS = 120
    NUM_COMMUTERS = 130
    GRID_WIDTH = 85
    GRID_HEIGHT = 85
```

#### B. Updated Argument Parser Defaults (Lines 1685-1689)
**Old:**
```python
parser.add_argument('--steps', type=int, default=100, ...)
parser.add_argument('--commuters', type=int, default=20, ...)
```

**New:**
```python
parser.add_argument('--steps', type=int, default=SIMULATION_STEPS, ...)  # 120
parser.add_argument('--commuters', type=int, default=NUM_COMMUTERS, ...)  # 130
```

---

## 📊 Summary of Parameter Changes

| Parameter | Old Value | New Value | Change |
|-----------|-----------|-----------|--------|
| Grid Size | 25×25 | 85×85 | 340% increase |
| Commuters | 20 | 130 | 650% increase |
| Steps | 100 | 120 | 20% increase |
| BPR α | 0.15 | 0.03 | 5× decrease |
| BPR β | 4.0 | 1.5 | 2.67× decrease |
| VOT Low | 0.13 | 5 | 38× increase |
| VOT Mid | 0.25 | 10 | 40× increase |
| VOT High | 0.50 | 20 | 40× increase |
| ASC Car | -1,000,000 | 0 | Fixed test value |
| ASC Bike | -1,000,000 | 0 | Fixed test value |
| ASC Bus | +2,000,000 | 0 | Fixed test value |
| ASC Train | +2,000,000 | 0 | Fixed test value |
| Uber1 Cap | 50 | 15 | 3.3× decrease |
| Uber1 Price | $1.2 | $15.5 | 13× increase |
| Uber2 Cap | 30 | 19 | 1.6× decrease |
| Uber2 Price | $1.0 | $16.5 | 16.5× increase |
| Bike1 Price | $0.5 | $2.5 | 5× increase |
| Bike2 Cap | 8 | 12 | 1.5× increase |
| Bike2 Price | $0.4 | $3.0 | 7.5× increase |
| Income Dist | [0.3,0.5,0.2] | [0.5,0.3,0.2] | Inverted |
| Random Seed | None | 42 | Added |
| Background Traffic | 0 | 120 | Added |

---

## ✅ Validation Checklist

- [x] Configuration file created with all aligned parameters
- [x] Random seeds set for reproducibility
- [x] Grid size aligned (85×85)
- [x] Population size aligned (130 commuters)
- [x] Simulation steps aligned (120)
- [x] BPR parameters aligned (α=0.03, β=1.5)
- [x] Value of Time aligned (5/10/20)
- [x] Utility coefficients aligned (removed extreme test values)
- [x] ASC values aligned (realistic values, not ±1000000)
- [x] Provider capacities aligned
- [x] Provider prices aligned
- [x] Income distribution aligned
- [x] Background traffic added
- [x] Run script defaults updated

---

## 🚀 Next Steps

1. **Test the changes:**
   ```bash
   cd maas_decentralised_with_market/maas-decentralised/abm/agents
   python run_decentralized_model.py --steps 120 --commuters 130
   ```

2. **Run validation script:**
   ```bash
   python validation_script.py
   ```

3. **Compare outputs:**
   - Mode shares should be within 10%
   - Travel times should be within 10%
   - Prices should be within 10%

---

## 📌 Important Notes

1. **Reproducibility:** Both models now use `RANDOM_SEED = 42` for identical random sequences
2. **Extreme Values Removed:** The decentralized model had test values (asc_car=-1000000) that forced all demand to public transport - these are now realistic
3. **Background Traffic:** Added time-varying background traffic to match centralized congestion patterns
4. **Config-Driven:** All parameters now come from `config.py` for easy maintenance
5. **Backward Compatible:** Config import has fallback defaults if file not found

---

## ⚠️ Known Limitations

1. **Public Transport Network:** Decentralized still uses hub-and-spoke (5 hubs) vs centralized's detailed 24-station network
2. **Routing Algorithm:** Decentralized uses simplified routing vs centralized's RAPTOR-like algorithm
3. **Blockchain Components:** Decentralized has NFT marketplace and blockchain - these are intentional architectural differences

These remaining differences are **intentional** and represent the core research question: centralized vs decentralized institutional design.

---

**Status:** ✅ All critical calibration fixes applied successfully!

