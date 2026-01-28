# Detailed Code Fixes for MaaS ABM Calibration

This document provides complete, ready-to-use code snippets for calibrating the decentralized model to match the centralized model.

---

## Fix 1: Configuration Parameters (CRITICAL)

### File: `maas_decentralised_with_market/maas-decentralised/config.py` (NEW FILE)

Create a new configuration file to centralize all parameters:

```python
"""
Configuration parameters aligned with centralized ABM model.
All values match ABM_ETOP_framework/MaaS-Centralised/spf_abm_analysis_separate/database_01.py
"""

# Random seed for reproducibility
RANDOM_SEED = 42

# Simulation parameters
SIMULATION_STEPS = 120
TIME_STEP_MINUTES = 10  # Each step represents 10 minutes
STEPS_PER_DAY = 144     # 24 hours * 6 (10-min intervals)

# Grid parameters
GRID_WIDTH = 85
GRID_HEIGHT = 85

# Population parameters
NUM_COMMUTERS = 130
INCOME_WEIGHTS = [0.5, 0.3, 0.2]  # [low, middle, high]
HEALTH_WEIGHTS = [0.9, 0.1]       # [good, poor]
PAYMENT_WEIGHTS = [0.8, 0.2]      # [PAYG, subscription]
DISABILITY_WEIGHTS = [0.2, 0.8]   # [has_disability, no_disability]
TECH_ACCESS_WEIGHTS = [0.95, 0.05]  # [has_access, no_access]

AGE_DISTRIBUTION = {
    (18, 25): 0.2, 
    (26, 35): 0.3, 
    (36, 45): 0.2, 
    (46, 55): 0.15, 
    (56, 65): 0.1, 
    (66, 75): 0.05,
}

# Value of Time (per 10 minutes)
VALUE_OF_TIME = {
    'low': 5, 
    'middle': 10, 
    'high': 20
}

# Utility function coefficients
UTILITY_FUNCTION_BASE_COEFFICIENTS = {
    'beta_C': -0.15,  # Cost coefficient
    'beta_T': -0.09,  # Time coefficient
    'beta_W': -0.04,  # Walk coefficient
    'beta_A': -0.04,  # Affordability coefficient
    'alpha': -0.01    # Constant
}

# Alternative-Specific Constants
ASC_VALUES = {
    'walk': 0,
    'bike': 0,
    'car': 0,
    'public': 0,
    'bus': 0,
    'train': 0,
    'maas': 8,      # Strong preference for MaaS bundles
    'bundle': 8,
    'default': 0
}

# Penalty coefficients
PENALTY_COEFFICIENTS = {
    'disability_bike_walk': 0.8,
    'age_health_bike_walk': 0.3,
    'no_tech_access_car_bike': 0.1
}

# Affordability thresholds
AFFORDABILITY_THRESHOLDS = {
    'low': 25, 
    'middle': 40, 
    'high': 130
}

# Flexibility adjustments
FLEXIBILITY_ADJUSTMENTS = {
    'low': 1.15, 
    'medium': 1.0, 
    'high': 0.85
}

# Congestion parameters (BPR function)
CONGESTION_ALPHA = 0.03
CONGESTION_BETA = 1.5
CONGESTION_CAPACITY = 10
CONGESTION_T_IJ_FREE_FLOW = 1.5
BACKGROUND_TRAFFIC_AMOUNT = 120
CHANCE_FOR_INSERTING_RANDOM_TRAFFIC = 0.2

# Provider parameters
UBER_LIKE1_CAPACITY = 15
UBER_LIKE1_PRICE = 15.5

UBER_LIKE2_CAPACITY = 19
UBER_LIKE2_PRICE = 16.5

BIKE_SHARE1_CAPACITY = 10
BIKE_SHARE1_PRICE = 2.5

BIKE_SHARE2_CAPACITY = 12
BIKE_SHARE2_PRICE = 3.0

# Public transport pricing
PUBLIC_PRICE_TABLE = {
    'train': {'on_peak': 3.0, 'off_peak': 2.6},
    'bus': {'on_peak': 2.4, 'off_peak': 2.0}
}

# Peak hours (in steps, 0-143 for a day)
PEAK_HOURS = [(36, 60), (90, 114)]

# Dynamic pricing parameters
DYNAMIC_MAAS_SURCHARGE_BASE_COEFFICIENTS = {
    'S_base': 0.02,
    'alpha': 0.10,
    'delta': 0.5
}

ALPHA_VALUES = {
    'UberLike1': 0.3,
    'UberLike2': 0.3,
    'BikeShare1': 0.25,
    'BikeShare2': 0.25
}

# Subsidy dataset
SUBSIDY_DATASET = {
    'low': {'bike': 0.50, 'car': 0.55, 'MaaS_Bundle': 0.5},
    'middle': {'bike': 0.23, 'car': 0.35, 'MaaS_Bundle': 0.35},
    'high': {'bike': 0.1, 'car': 0.05, 'MaaS_Bundle': 0.1},
}
```

---

## Fix 2: Model Initialization

### File: `maas_decentralised_with_market/maas-decentralised/abm/agents/decentralized_abm_model.py`

```python
# Add at top of file
import sys
import os
# Add path to config
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../..'))
from config import *
import random
import numpy as np

class DecentralizedMaaSModel(Model):
    def __init__(self, 
                 num_providers=20,
                 grid_width=GRID_WIDTH,  # Use config
                 grid_height=GRID_HEIGHT,  # Use config
                 num_commuters=NUM_COMMUTERS,  # Use config
                 income_weights=INCOME_WEIGHTS,  # Use config
                 health_weights=HEALTH_WEIGHTS,  # Use config
                 payment_weights=PAYMENT_WEIGHTS,  # Use config
                 age_distribution=AGE_DISTRIBUTION,  # Use config
                 disability_weights=DISABILITY_WEIGHTS,  # Use config
                 tech_access_weights=TECH_ACCESS_WEIGHTS,  # Use config
                 uber_like1_capacity=UBER_LIKE1_CAPACITY,  # Use config
                 uber_like1_price=UBER_LIKE1_PRICE,  # Use config
                 uber_like2_capacity=UBER_LIKE2_CAPACITY,  # Use config
                 uber_like2_price=UBER_LIKE2_PRICE,  # Use config
                 bike_share1_capacity=BIKE_SHARE1_CAPACITY,  # Use config
                 bike_share1_price=BIKE_SHARE1_PRICE,  # Use config
                 bike_share2_capacity=BIKE_SHARE2_CAPACITY,  # Use config
                 bike_share2_price=BIKE_SHARE2_PRICE,  # Use config
                 stations=None,
                 routes=None,
                 transfers=None,
                 blockchain_config="../../blockchain_config.json",
                 market_type="hybrid",
                 time_decay_factor=0.1,
                 min_price_ratio=0.5):
        
        super().__init__()
        
        # SET RANDOM SEEDS FIRST - CRITICAL FOR REPRODUCIBILITY
        random.seed(RANDOM_SEED)
        np.random.seed(RANDOM_SEED)
        
        # Configure logging
        logging.basicConfig(level=logging.INFO)
        self.logger = logging.getLogger("DecentralizedMaaSModel")
        self.num_providers = num_providers
        
        # ... rest of initialization
```

---

## Fix 3: Commuter Utility Coefficients

### File: `maas_decentralised_with_market/maas-decentralised/abm/agents/decentralized_commuter.py`

Replace the `_initialize_utility_coefficients` method (lines 100-148):

```python
def _initialize_utility_coefficients(self):
    """
    Utility coefficients matching centralized model.
    Based on ABM_ETOP_framework database_01.py and agent_commuter_03.py
    """
    from config import (UTILITY_FUNCTION_BASE_COEFFICIENTS, ASC_VALUES,
                       VALUE_OF_TIME, PENALTY_COEFFICIENTS)

    # Base coefficients from centralized model
    base_beta_c = UTILITY_FUNCTION_BASE_COEFFICIENTS['beta_C']  # -0.15
    base_beta_t = UTILITY_FUNCTION_BASE_COEFFICIENTS['beta_T']  # -0.09
    base_beta_w = UTILITY_FUNCTION_BASE_COEFFICIENTS['beta_W']  # -0.04
    base_beta_a = UTILITY_FUNCTION_BASE_COEFFICIENTS['beta_A']  # -0.04
    alpha = UTILITY_FUNCTION_BASE_COEFFICIENTS['alpha']  # -0.01

    # Income-specific adjustments (matching centralized logic)
    if self.income_level == 'high':
        # High income: Less price sensitive, more time sensitive
        beta_cost = base_beta_c * 0.9
        beta_time = base_beta_t * 1.2
    elif self.income_level == 'middle':
        # Middle income: Moderate sensitivity
        beta_cost = base_beta_c * 1.0
        beta_time = base_beta_t * 1.0
    else:  # low
        # Low income: More price sensitive, less time sensitive
        beta_cost = base_beta_c * 1.5
        beta_time = base_beta_t * 0.85

    # Walk coefficient with disability/health adjustment
    beta_walk = base_beta_w
    if self.has_disability or self.health_status == 'poor':
        beta_walk = beta_walk * 2.0

    # Wait time coefficient (reasonable extension)
    beta_wait = beta_time * 1.5

    # Store VOT from config
    self.vot = VALUE_OF_TIME.get(self.income_level, VALUE_OF_TIME['middle'])

    return {
        'beta_cost': beta_cost,
        'beta_time': beta_time,
        'beta_walk': beta_walk,
        'beta_wait': beta_wait,
        'beta_affordability': base_beta_a,
        'alpha': alpha,
        'beta_reliability': 0.5,  # Reasonable default
        # ASC values from config
        'asc_car': ASC_VALUES['car'],
        'asc_bike': ASC_VALUES['bike'],
        'asc_bus': ASC_VALUES['bus'],
        'asc_train': ASC_VALUES['train'],
        'asc_walk': ASC_VALUES['walk'],
        'asc_bundle': ASC_VALUES['maas'],
        'asc_public': ASC_VALUES['public'],
        'asc_nft': 0
    }
```

Add penalty and affordability methods:

```python
def calculate_penalty(self, gc, mode=''):
    """
    Calculate penalty based on personal attributes.
    Matches centralized model logic.
    """
    from config import PENALTY_COEFFICIENTS

    penalty = 0
    if self.has_disability and mode in ['bike', 'walk']:
        penalty += PENALTY_COEFFICIENTS['disability_bike_walk'] * gc
    if self.age >= 65 or self.health_status != 'good':
        if mode in ['bike', 'walk']:
            penalty += PENALTY_COEFFICIENTS['age_health_bike_walk'] * gc
    if not self.tech_access and mode in ['car', 'bike']:
        penalty += PENALTY_COEFFICIENTS['no_tech_access_car_bike'] * gc
    return penalty

def calculate_affordability_adjustment(self, price):
    """
    Calculate affordability adjustment.
    Matches centralized model logic.
    """
    from config import AFFORDABILITY_THRESHOLDS

    threshold = AFFORDABILITY_THRESHOLDS.get(self.income_level,
                                            AFFORDABILITY_THRESHOLDS['middle'])
    if price > threshold:
        return 2 * price  # Significant adjustment to decrease utility
    else:
        return 0

def get_value_of_time(self, request_id=None):
    """
    Get value of time with flexibility adjustment.
    Matches centralized model logic.
    """
    from config import FLEXIBILITY_ADJUSTMENTS

    base_vot = self.vot

    if request_id and request_id in self.requests:
        flexibility = self.requests[request_id].get('flexible_time', 'medium')
        adjustment = FLEXIBILITY_ADJUSTMENTS.get(flexibility,
                                                FLEXIBILITY_ADJUSTMENTS['medium'])
        return base_vot * adjustment

    return base_vot
```

---

## Fix 4: BPR Congestion Function

### File: `maas_decentralised_with_market/maas-decentralised/abm/agents/decentralized_abm_model.py`

Replace `calculate_bpr_time` method (around line 640):

```python
def calculate_bpr_time(self, origin, destination, free_flow_time):
    """
    BPR congestion model aligned with centralized model.
    T = T_free * (1 + alpha * (Volume/Capacity)^beta)

    Matches ABM_ETOP_framework agent_MaaS_03.py calculate_congested_travel_time
    """
    from config import (CONGESTION_ALPHA, CONGESTION_BETA,
                       CONGESTION_CAPACITY, BACKGROUND_TRAFFIC_AMOUNT)

    # Count active car trips
    current_volume = self.count_active_car_trips()

    # Add background traffic to match centralized
    total_volume = current_volume + BACKGROUND_TRAFFIC_AMOUNT

    # Use fixed capacity from config
    capacity = CONGESTION_CAPACITY

    # BPR formula
    congestion_factor = (1 + CONGESTION_ALPHA *
                        (total_volume / max(capacity, 1)) ** CONGESTION_BETA)

    congested_time = free_flow_time * congestion_factor

    return congested_time

def count_active_car_trips(self):
    """Count active car trips for BPR volume calculation."""
    count = 0
    for commuter in getattr(self, 'commuters', {}).values():
        for trip in getattr(commuter, 'active_trips', {}).values():
            if (trip.get('status') == 'in_progress' and
                trip.get('option', {}).get('mode') == 'car'):
                count += 1
    return count
```

Add background traffic insertion (matching centralized):

```python
def insert_background_traffic(self):
    """
    Insert background traffic to simulate ambient congestion.
    Matches centralized model's insert_time_varying_traffic.
    """
    from config import (BACKGROUND_TRAFFIC_AMOUNT,
                       CHANCE_FOR_INSERTING_RANDOM_TRAFFIC, PEAK_HOURS)

    current_step = self.current_step
    ticks_in_day = 144
    current_day_tick = current_step % ticks_in_day

    # Check if in peak hours
    is_peak = any(start <= current_day_tick < end for start, end in PEAK_HOURS)

    # Define traffic intensity based on time of day
    if 36 <= current_day_tick < 48:  # Early morning rush
        traffic_multiplier = 3.0
    elif 48 <= current_day_tick < 60:  # Late morning rush
        traffic_multiplier = 2.5
    elif 90 <= current_day_tick < 102:  # Early evening rush
        traffic_multiplier = 2.5
    elif 102 <= current_day_tick < 114:  # Late evening rush
        traffic_multiplier = 3.0
    elif (60 <= current_day_tick < 90) or (114 <= current_day_tick < 130):
        traffic_multiplier = 1.0
    else:  # Night/early morning
        traffic_multiplier = 0.3

    # Calculate traffic amount
    adjusted_traffic_amount = int(BACKGROUND_TRAFFIC_AMOUNT * traffic_multiplier)

    # Store for BPR calculation
    if not hasattr(self, 'background_traffic_count'):
        self.background_traffic_count = 0
    self.background_traffic_count = adjusted_traffic_amount

    return adjusted_traffic_amount
```

Call this in the `step()` method:

```python
def step(self):
    """Execute one step of the model."""
    # Insert background traffic first
    self.insert_background_traffic()

    # ... rest of step logic
```

---

## Fix 5: Public Transport Network

### File: `maas_decentralised_with_market/maas-decentralised/abm/agents/pt_network_data.py` (NEW FILE)

```python
"""
Public transport network data matching centralized model.
Copied from ABM_ETOP_framework database_01.py
"""

stations = {
    'train': {
        # T2 Airport, Inner West & South Line
        'T2-1': (10, 5), 'T2-2': (15, 10), 'T2-3': (20, 15),
        'T2-4': (25, 20), 'T2-5': (30, 25),

        # T3 Bankstown Line
        'T3-1': (20, 5), 'T3-2': (20, 10), 'T3-3': (20, 15),
        'T3-4': (20, 20), 'T3-5': (20, 25), 'T3-6': (25, 30),

        # T5 Cumberland Line
        'T5-1': (10, 15), 'T5-2': (10, 20), 'T5-3': (10, 25), 'T5-4': (10, 30),

        # T6 Carlingford Line
        'T6-1': (25, 5), 'T6-2': (25, 10), 'T6-3': (25, 15),
        'T6-4': (25, 20), 'T6-5': (25, 25), 'T6-6': (30, 30)
    },
    'bus': {
        # Horizontal bus routes
        'B21': (5, 7), 'B22': (10, 7), 'B23': (15, 7),
        'B24': (20, 7), 'B25': (25, 7), 'B26': (30, 7),
        'B28': (5, 17), 'B29': (10, 17), 'B30': (15, 17),
        'B31': (20, 17), 'B32': (25, 17), 'B33': (30, 17),
        'B35': (5, 27), 'B36': (10, 27), 'B37': (15, 27),
        'B38': (20, 27), 'B39': (25, 27), 'B40': (30, 27),

        # Vertical bus routes
        'B49': (6, 5), 'B50': (6, 10), 'B51': (6, 15),
        'B52': (6, 20), 'B53': (6, 25), 'B54': (6, 30),
        'B56': (16, 5), 'B57': (16, 10), 'B58': (16, 15),
        'B59': (16, 20), 'B60': (16, 25), 'B61': (16, 30),
        'B63': (26, 5), 'B64': (26, 10), 'B65': (26, 15),
        'B66': (26, 20), 'B67': (26, 25), 'B68': (26, 30)
    }
}

routes = {
    'train': {
        'RT2': ['T2-1', 'T2-2', 'T2-3', 'T2-4', 'T2-5'],
        'RT3': ['T3-1', 'T3-2', 'T3-3', 'T3-4', 'T3-5', 'T3-6'],
        'RT5': ['T5-1', 'T5-2', 'T5-3', 'T5-4'],
        'RT6': ['T6-1', 'T6-2', 'T6-3', 'T6-4', 'T6-5', 'T6-6']
    },
    'bus': {
        # Horizontal routes
        'RB6': ['B21', 'B22', 'B23', 'B24', 'B25', 'B26'],
        'RB7': ['B28', 'B29', 'B30', 'B31', 'B32', 'B33'],
        'RB8': ['B35', 'B36', 'B37', 'B38', 'B39', 'B40'],

        # Vertical routes
        'RB10': ['B49', 'B50', 'B51', 'B52', 'B53', 'B54'],
        'RB11': ['B56', 'B57', 'B58', 'B59', 'B60', 'B61'],
        'RB12': ['B63', 'B64', 'B65', 'B66', 'B67', 'B68']
    }
}

transfers = {
    # Bus-to-bus transfers
    ('B42', 'B55'): 0.3,

    # Train-bus transfers
    ('T2-1', 'B22'): 0.02, ('T5-1', 'B29'): 0.41, ('T5-3', 'B36'): 0.32,
    ('T2-2', 'B57'): 0.34,
    ('T3-1', 'B24'): 0.5, ('T2-3', 'T3-3'): 0.21, ('T2-3', 'B31'): 0.65,
    ('T3-3', 'B31'): 0.48, ('T3-5', 'B38'): 0.28,
    ('T6-1', 'B63'): 0.7, ('T6-1', 'B25'): 0.31, ('T6-2', 'B64'): 0.36,
    ('T6-3', 'B65'): 0.23, ('T6-4', 'T2-4'): 0.1,
    ('T2-4', 'B66'): 0.18, ('T6-4', 'B66'): 0.21, ('T6-5', 'B67'): 0.31,
    ('T6-5', 'B39'): 0.25, ('T3-6', 'B68'): 0.11,
    ('T2-5', 'B40'): 0.39,

    # Reverse transfers
    ('B22', 'T2-1'): 0.21, ('B29', 'T5-1'): 0.22, ('B36', 'T5-3'): 0.22,
    ('B24', 'T3-1'): 0.17, ('T3-3', 'T2-3'): 0.11, ('B31', 'T2-3'): 0.36,
    ('B31', 'T3-3'): 0.25, ('B38', 'T3-5'): 0.3,
    ('B63', 'T6-1'): 0.3, ('B25', 'T6-1'): 0.31, ('B64', 'T6-2'): 0.24,
    ('B65', 'T6-3'): 0.17, ('T6-4', 'T2-4'): 0.24,
    ('B66', 'T2-4'): 0.21, ('B66', 'T6-4'): 0.23, ('B67', 'T6-5'): 0.1,
    ('B39', 'T6-5'): 0.37, ('B68', 'T3-6'): 0.11,
    ('B40', 'T2-5'): 0.3
}
```

---

## Fix 6: Run Script Updates

### File: `maas_decentralised_with_market/maas-decentralised/abm/agents/run_decentralized_model.py`

Update default parameters:

```python
def run_simulation(steps=SIMULATION_STEPS,  # Use config default (120)
                  num_commuters=NUM_COMMUTERS,  # Use config default (130)
                  num_providers=20,
                  no_plots=False,
                  network='localhost',
                  rpc_url=None,
                  chain_id=None,
                  export_db=False,
                  enable_proactive_segments=True):
    """
    Run the MaaS simulation with parameters matching centralized model.
    """
    from config import RANDOM_SEED
    import random
    import numpy as np

    # Set seeds at the start
    random.seed(RANDOM_SEED)
    np.random.seed(RANDOM_SEED)

    print(f"🎲 Random seed set to: {RANDOM_SEED}")
    print(f"📊 Running simulation with {num_commuters} commuters for {steps} steps")

    # ... rest of function
```

---

## Summary of Changes

### Critical Files Modified:
1. ✅ **config.py** (NEW) - Centralized configuration
2. ✅ **pt_network_data.py** (NEW) - PT network data
3. ✅ **decentralized_abm_model.py** - Model initialization, BPR, background traffic
4. ✅ **decentralized_commuter.py** - Utility coefficients, VOT, penalties
5. ✅ **run_decentralized_model.py** - Default parameters

### Testing After Changes:

```bash
cd maas_decentralised_with_market/maas-decentralised
python abm/agents/run_decentralized_model.py --steps 120 --num_commuters 130
```

Expected output should show:
- Grid: 85×85
- Commuters: 130
- Steps: 120
- Random seed: 42
- BPR α=0.03, β=1.5
- VOT: 5/10/20 for low/mid/high

---

**Next Steps:**
1. Implement these fixes in order
2. Test each fix individually
3. Run comparison test with centralized model
4. Document any remaining differences
