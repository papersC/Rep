# MaaS ABM Calibration Report: Centralized vs Decentralized Models

**Date:** 2026-01-20  
**Objective:** Calibrate two Multi-Agent Simulation (MaaS) Agent-Based Models to ensure identical behavior in all non-institutional aspects.

## Executive Summary

This report provides a comprehensive analysis of alignment between:
- **Centralized MaaS ABM:** `ABM_ETOP_framework` 
- **Decentralized MaaS ABM:** `maas_decentralised_with_market`

The analysis follows Table 1 (Validity Checklist) and Table 2 (Output Metrics) to identify mismatches and provide specific code-level recommendations for calibration.

---

## Repository Structure Overview

### Centralized Model
- **Main Framework:** `ABM_ETOP_framework/MaaS-Centralised/spf_abm_analysis_separate/`
- **Key Files:**
  - `database_01.py` - Configuration parameters
  - `agent_commuter_03.py` - Commuter agent logic
  - `agent_MaaS_03.py` - Central coordinator/routing
  - `agent_service_provider_03.py` - Service providers

### Decentralized Model
- **Main Framework:** `maas_decentralised_with_market/maas-decentralised/abm/`
- **Key Files:**
  - `agents/decentralized_abm_model.py` - Main model
  - `agents/decentralized_commuter.py` - Commuter agent
  - `agents/decentralized_provider.py` - Service providers
  - `agents/run_decentralized_model.py` - Simulation runner

---

## A. SIMULATION ENVIRONMENT

### A.1 Time Parameters

| Item | Centralized | Decentralized | Status | Priority |
|------|-------------|---------------|--------|----------|
| **Simulation Steps** | 120 | 100 (default) | ❌ MISMATCH | **CRITICAL** |
| **Time Step Length** | 10 minutes (implicit) | 10 minutes (implicit) | ⚠️ VERIFY | HIGH |
| **Steps per Day** | 144 (24h × 6) | 144 | ✅ MATCH | - |
| **Peak Hours** | (36-60, 90-114) | (36-60, 90-114) | ✅ MATCH | - |

#### Issues Identified:
1. **Different simulation horizons** - Centralized runs 120 steps, Decentralized defaults to 100
2. **Time step representation not explicitly documented** in either model

#### Recommended Fixes:

**Centralized (`database_01.py`):**
```python
# Line 3: Add explicit time step documentation
SIMULATION_STEPS = 120  # Total simulation steps
TIME_STEP_MINUTES = 10  # Each step represents 10 minutes
STEPS_PER_DAY = 144     # 24 hours * 6 (10-min intervals)
```

**Decentralized (`run_decentralized_model.py`):**
```python
# Line 109: Change default to match centralized
total_steps=120,  # Changed from 100 to match centralized model
TIME_STEP_MINUTES = 10  # Each step represents 10 minutes
STEPS_PER_DAY = 144
```

### A.2 Space Parameters

| Item | Centralized | Decentralized | Status | Priority |
|------|-------------|---------------|--------|----------|
| **Grid Width** | 85 | 25 | ❌ MISMATCH | **CRITICAL** |
| **Grid Height** | 85 | 25 | ❌ MISMATCH | **CRITICAL** |
| **Topology** | Grid (torus=False) | Grid (torus=False) | ✅ MATCH | - |

#### Issues Identified:
1. **Drastically different grid sizes** - Centralized uses 85×85, Decentralized uses 25×25
2. This affects travel distances, congestion patterns, and accessibility

#### Recommended Fixes:

**Decentralized (`decentralized_abm_model.py`):**
```python
# Line 30-31: Change to match centralized
def __init__(self, 
             num_providers=20,
             grid_width=85,   # Changed from 25
             grid_height=85,  # Changed from 25
             num_commuters=20,
```

**Note:** This change will require adjusting:
- Hub locations (currently offset=20, may need to be offset=30-40 for 85×85 grid)
- Public transport station coordinates
- OD matrix generation logic

### A.3 Network Topology & Congestion

| Item | Centralized | Decentralized | Status | Priority |
|------|-------------|---------------|--------|----------|
| **Free-flow time** | 1.5 ticks/segment | Implicit (varies) | ⚠️ MISMATCH | HIGH |
| **BPR Alpha (α)** | 0.03 | 0.15 | ❌ MISMATCH | **CRITICAL** |
| **BPR Beta (β)** | 1.5 | 4.0 | ❌ MISMATCH | **CRITICAL** |
| **Capacity** | 10 vehicles/segment | 30% of commuters | ❌ MISMATCH | **CRITICAL** |
| **Background Traffic** | 120 vehicles | None | ❌ MISMATCH | **CRITICAL** |

#### Issues Identified:

**BPR Function Comparison:**

*Centralized (`agent_MaaS_03.py`, line 231-235):*
```python
def calculate_congested_travel_time(self, V_ij, C_ij, T_ij_free_flow):
    congestion_factor = (1 + self.congestion_alpha * (V_ij / max(C_ij, 1)) ** self.congestion_beta)
    congested_time = T_ij_free_flow * congestion_factor
    return congested_time
# Where: alpha=0.03, beta=1.5, capacity=10, free_flow=1.5
```

*Decentralized (`decentralized_abm_model.py`, line 640-656):*
```python
def calculate_bpr_time(self, origin, destination, free_flow_time):
    current_volume = self.count_active_commuters() * 0.6
    road_capacity = max(1, self.num_commuters * 0.3)
    alpha = 0.15
    beta = 4.0
    congestion_factor = 1 + alpha * math.pow((current_volume / road_capacity), beta)
    # Only applies during peak hours
    if is_peak:
        return free_flow_time * congestion_factor
    return free_flow_time
```

**Key Differences:**
1. **Alpha:** 0.03 vs 0.15 (5× difference)
2. **Beta:** 1.5 vs 4.0 (2.67× difference - much steeper congestion curve)
3. **Capacity:** Fixed 10 vs dynamic (30% of commuters)
4. **Application:** Always applied vs peak-only
5. **Volume calculation:** Segment-specific vs global
6. **Background traffic:** Centralized adds 120 background vehicles, Decentralized has none

#### Recommended Fixes:

**Decentralized (`decentralized_abm_model.py`):**
```python
# Line 640-656: Replace with centralized-compatible BPR
def calculate_bpr_time(self, origin, destination, free_flow_time):
    """
    BPR congestion model aligned with centralized model.
    T = T_free * (1 + alpha * (Volume/Capacity)^beta)
    """
    # Match centralized parameters
    alpha = 0.03  # Changed from 0.15
    beta = 1.5    # Changed from 4.0

    # Use segment-specific volume (requires tracking)
    # For now, approximate with global volume
    current_volume = self.count_active_car_trips()

    # Add background traffic to match centralized
    background_traffic = 120  # Match centralized
    total_volume = current_volume + background_traffic

    # Fixed capacity to match centralized
    road_capacity = 10  # Changed from dynamic calculation

    # Apply congestion at all times (not just peak)
    congestion_factor = 1 + alpha * math.pow((total_volume / road_capacity), beta)

    return free_flow_time * congestion_factor
```

**Additional Required Changes:**
1. Add segment-level traffic tracking (like centralized's `ShareServiceBookingLog`)
2. Implement `insert_time_varying_traffic()` method
3. Track route details for each active trip

---

## B. DEMAND GENERATION

### B.1 Population Parameters

| Item | Centralized | Decentralized | Status | Priority |
|------|-------------|---------------|--------|----------|
| **Total Agents** | 130 | 20 | ❌ MISMATCH | **CRITICAL** |
| **Income Weights** | [0.5, 0.3, 0.2] | [0.3, 0.5, 0.2] | ❌ MISMATCH | **CRITICAL** |
| **Health Weights** | [0.9, 0.1] | [0.8, 0.2] | ❌ MISMATCH | MEDIUM |
| **Payment Weights** | [0.8, 0.2] | [0.7, 0.3] | ❌ MISMATCH | MEDIUM |
| **Disability Weights** | [0.2, 0.8] | [0.1, 0.9] | ❌ MISMATCH | MEDIUM |
| **Tech Access Weights** | [0.95, 0.05] | [0.85, 0.15] | ❌ MISMATCH | MEDIUM |

#### Issues Identified:
1. **Population size differs by 6.5×** - This fundamentally changes congestion, demand patterns
2. **Income distribution inverted** - Centralized has 50% low-income, Decentralized has 30%
3. **All demographic weights differ** - Affects equity metrics and mode choice

#### Recommended Fixes:

**Decentralized (`decentralized_abm_model.py`):**
```python
# Line 32-37: Change to match centralized
def __init__(self,
             num_providers=20,
             grid_width=85,
             grid_height=85,
             num_commuters=130,  # Changed from 20
             income_weights=[0.5, 0.3, 0.2],  # Changed from [0.3, 0.5, 0.2]
             health_weights=[0.9, 0.1],  # Changed from [0.8, 0.2]
             payment_weights=[0.8, 0.2],  # Changed from [0.7, 0.3]
             age_distribution={(18, 25): 0.2, (26, 35): 0.3, (36, 45): 0.2,
                              (46, 55): 0.15, (56, 65): 0.1, (66, 75): 0.05},
             disability_weights=[0.2, 0.8],  # Changed from [0.1, 0.9]
             tech_access_weights=[0.95, 0.05],  # Changed from [0.85, 0.15]
```

**Decentralized (`run_decentralized_model.py`):**
```python
# Line 105: Update default
num_commuters=130,  # Changed from 20
```

### B.2 Age Distribution

**Centralized (`database_01.py`, lines 18-25):**
```python
age_distribution = {
    (18, 25): 0.2,
    (26, 35): 0.3,
    (36, 45): 0.2,
    (46, 55): 0.15,
    (56, 65): 0.1,
    (66, 75): 0.05,
}
```

**Decentralized (`decentralized_abm_model.py`, line 36):**
```python
age_distribution={(18, 30): 0.25, (31, 45): 0.3, (46, 65): 0.3, (66, 85): 0.15}
```

#### Issues:
- Different age brackets
- Different distributions
- Centralized max age 75, Decentralized max age 85

#### Recommended Fix:
**Decentralized:** Use exact same age distribution as centralized

### B.3 OD Matrices and Trip Generation

| Item | Centralized | Decentralized | Status | Priority |
|------|-------------|---------------|--------|----------|
| **OD Generation** | Not explicitly seeded | Not explicitly seeded | ⚠️ VERIFY | HIGH |
| **Random Seeds** | Not set | Not set | ❌ MISSING | **CRITICAL** |
| **Trip Purpose** | Implicit (work/trip) | Implicit | ⚠️ VERIFY | MEDIUM |

#### Issues Identified:
1. **No common random seed control** - Results will not be reproducible
2. **OD generation logic differs** - Centralized uses hub-based, Decentralized uses random
3. **No explicit trip purpose tracking** in either model

#### Recommended Fixes:

**Both Models - Add at initialization:**
```python
# Set random seeds for reproducibility
import random
import numpy as np

RANDOM_SEED = 42  # Common seed for both models

random.seed(RANDOM_SEED)
np.random.seed(RANDOM_SEED)
```

**Centralized (`database_01.py`):**
```python
# Add after line 2
RANDOM_SEED = 42
```

**Decentralized (`decentralized_abm_model.py`):**
```python
# Add in __init__ before agent creation (around line 75)
random.seed(42)
np.random.seed(42)
```

---

## C. MODE & SERVICE AVAILABILITY

### C.1 Mode Set

| Mode | Centralized | Decentralized | Status |
|------|-------------|---------------|--------|
| **Walk** | ✅ Available | ✅ Available | ✅ MATCH |
| **Bike** | ✅ BikeShare1/2 | ✅ BikeShare1/2 | ✅ MATCH |
| **Car** | ✅ UberLike1/2 | ✅ UberLike1/2 | ✅ MATCH |
| **Bus** | ✅ Public Transport | ✅ BusLine_* | ⚠️ DIFFERENT |
| **Train** | ✅ Public Transport | ✅ TrainLine_* | ⚠️ DIFFERENT |
| **MaaS Bundle** | ✅ Available | ✅ Available | ✅ MATCH |

### C.2 Public Transport Routes

**Centralized (`database_01.py`, lines 183-231):**
- **Train Stations:** 24 stations across 4 lines (T2, T3, T5, T6)
- **Bus Stations:** 24 stations across 6 routes
- **Transfers:** 42 defined transfer points with specific times

**Decentralized (`decentralized_abm_model.py`, lines 288-350):**
- **Bus Routes:** Hub-and-spoke (North-South, West-East)
- **Train Routes:** Hub-and-spoke (North-South, West-East)
- **Stations:** 5 hubs (CBD, North, South, East, West)
- **No explicit transfer times**

#### Issues Identified:
1. **Completely different PT network topology**
2. **Centralized has detailed station network, Decentralized has simplified hub-spoke**
3. **No RAPTOR algorithm in Decentralized** - uses simplified routing
4. **Transfer times not defined in Decentralized**

#### Recommended Fixes:

**Option 1: Align Decentralized to Centralized (Recommended)**

**Decentralized (`decentralized_abm_model.py`):**
```python
# Replace _create_public_transport_providers with centralized station data
def _create_public_transport_providers(self):
    """
    Create public transport providers matching centralized model.
    """
    # Import station data from centralized model
    from centralized_config import stations, routes, transfers

    self.stations = stations
    self.routes = routes
    self.transfers = transfers

    # Create providers for each route
    for mode in ['bus', 'train']:
        for route_id, station_list in routes[mode].items():
            # Create provider for this route
            pt = PublicTransportProvider(
                unique_id=9000 + len(self.public_transport_providers),
                model=self,
                pos=stations[mode][station_list[0]],
                route_stations=[stations[mode][s] for s in station_list],
                schedule_interval=4 if mode == 'bus' else 10,
                capacity_per_trip=8 if mode == 'bus' else 90,
                base_fare=2.0 if mode == 'bus' else 3.0,
                company_name=f"{mode.capitalize()}_{route_id}",
                blockchain_interface=self.blockchain_interface,
                mode_type=mode,
                speed_modifier=1.5 if mode == 'bus' else 2.0
            )
            self.schedule.add(pt)
            self.public_transport_providers.append(pt)
```

**Option 2: Simplify Centralized to Match Decentralized**
- Not recommended as it loses detail and realism

### C.3 Routing Algorithms

| Item | Centralized | Decentralized | Status | Priority |
|------|-------------|---------------|--------|----------|
| **PT Routing** | Dijkstra-like (find_optimal_route) | None (direct hub routing) | ❌ MISMATCH | **CRITICAL** |
| **Car Routing** | Dijkstra with congestion | Simple distance | ❌ MISMATCH | **CRITICAL** |
| **RAPTOR** | Not implemented | Not implemented | ✅ MATCH | - |

#### Issues Identified:
1. **Centralized has sophisticated routing** (`find_optimal_route` in `agent_MaaS_03.py`)
2. **Decentralized lacks equivalent routing logic**
3. **Neither implements true RAPTOR** despite checklist requirement

#### Recommended Fixes:

**Decentralized - Add routing logic:**
```python
# Add to decentralized_abm_model.py
def find_optimal_route(self, origin_point, destination_point):
    """
    Find optimal public transport route using Dijkstra-like algorithm.
    Matches centralized model implementation.
    """
    import heapq
    import collections

    origin_mode, origin_station = self.find_nearest_station_any_mode(origin_point)
    destination_mode, destination_station = self.find_nearest_station_any_mode(destination_point)

    best_times = collections.defaultdict(lambda: float('inf'))
    best_paths = {}
    best_times[origin_station] = 0

    queue = [(0, origin_station)]
    visited = set()

    while queue:
        current_time, current_station = heapq.heappop(queue)

        if current_station in visited:
            continue
        visited.add(current_station)

        if current_station == destination_station:
            break

        # Process routes
        for mode in self.routes:
            route_ids = self.get_routes_through_station(mode, current_station)
            for route_id in route_ids:
                route_stations = self.routes[mode][route_id]
                try:
                    station_idx = route_stations.index(current_station)
                    for next_idx in [station_idx-1, station_idx+1]:
                        if 0 <= next_idx < len(route_stations):
                            next_station = route_stations[next_idx]
                            travel_time = 0.8  # Match centralized
                            arrival_time = current_time + travel_time

                            if arrival_time < best_times[next_station]:
                                best_times[next_station] = arrival_time
                                best_paths[next_station] = current_station
                                heapq.heappush(queue, (arrival_time, next_station))
                except ValueError:
                    continue

        # Process transfers
        transfers = self.get_transfers_from_station(current_station)
        for next_station, transfer_time in transfers:
            arrival_time = current_time + transfer_time
            if arrival_time < best_times[next_station]:
                best_times[next_station] = arrival_time
                best_paths[next_station] = current_station
                heapq.heappush(queue, (arrival_time, next_station))

    # Reconstruct path
    path = []
    current = destination_station
    while current != origin_station:
        path.append(current)
        current = best_paths.get(current)
        if current is None:
            return None
    path.append(origin_station)
    path.reverse()

    return path
```

---

## D. AGENT ATTRIBUTES (COMMUTERS)

### D.1 Value of Time (VOT)

**Centralized (`database_01.py`, lines 56-58):**
```python
VALUE_OF_TIME = {
    'low': 5, 'middle': 10, 'high': 20
}
```

**Decentralized (`decentralized_commuter.py`, lines 47, 102):**
```python
self.base_vot = {'high': 0.50, 'middle': 0.25, 'low': 0.13}.get(income_level, 0.25)
self.vot = {'low': 0.15, 'middle': 0.3, 'high': 0.6}.get(self.income_level, 0.3)
```

#### Issues:
1. **Completely different VOT scales** - Centralized uses 5/10/20, Decentralized uses 0.13/0.25/0.50
2. **Decentralized has TWO VOT variables** (base_vot and vot)
3. **Units unclear** - likely different interpretations

#### Recommended Fix:
**Decentralized (`decentralized_commuter.py`):**
```python
# Line 47: Change to match centralized
self.base_vot = {'low': 5, 'middle': 10, 'high': 20}.get(income_level, 10)

# Line 102: Remove duplicate, use base_vot
# Delete: self.vot = {'low': 0.15, 'middle': 0.3, 'high': 0.6}.get(self.income_level, 0.3)
```

### D.2 Utility Function Coefficients

**Centralized (`database_01.py`, lines 64-70):**
```python
UTILITY_FUNCTION_BASE_COEFFICIENTS = {
    'beta_C': -0.15,  # Cost coefficient
    'beta_T': -0.09,  # Time coefficient
    'beta_W': -0.04,  # Walk coefficient
    'beta_A': -0.04,  # Affordability coefficient
    'alpha': -0.01    # Constant
}
```

**Decentralized (`decentralized_commuter.py`, lines 100-148):**
```python
# Income-specific with extreme values
if self.income_level == 'high':
    beta_cost = -0.005
    beta_time = -1.5
    beta_walk = -3.0
    beta_wait = -3.0
    asc_car = -1000000.0  # Extremely negative!
elif self.income_level == 'middle':
    beta_cost = -0.35
    beta_time = -0.5
    beta_walk = -1.5
    beta_wait = -2.0
    asc_car = -1000000.0
else:  # low
    beta_cost = -2.0
    beta_time = -0.1
    beta_walk = -0.5
    beta_wait = -0.5
    asc_car = -1000000.0
```

#### Issues Identified:
1. **Completely different coefficient structures**
2. **Decentralized uses extreme ASC values** (-1,000,000 for car!) - appears to be test code
3. **Different income-specific adjustments**
4. **Decentralized adds random noise** to coefficients
5. **Missing beta_A (affordability) in Decentralized**

#### Recommended Fixes:

**Decentralized (`decentralized_commuter.py`):**
```python
# Lines 100-148: Replace with centralized-compatible coefficients
def _initialize_utility_coefficients(self):
    """Utility coefficients matching centralized model."""
    # Base coefficients from centralized model
    base_beta_c = -0.15
    base_beta_t = -0.09
    base_beta_w = -0.04
    base_beta_a = -0.04
    alpha = -0.01

    # Income-specific adjustments (matching centralized logic)
    if self.income_level == 'high':
        beta_cost = base_beta_c * 0.9   # Less price sensitive
        beta_time = base_beta_t * 1.2   # More time sensitive
    elif self.income_level == 'middle':
        beta_cost = base_beta_c * 1.0
        beta_time = base_beta_t * 1.0
    else:  # low
        beta_cost = base_beta_c * 1.5   # More price sensitive
        beta_time = base_beta_t * 0.85  # Less time sensitive

    # Additional sensitivity for disability/poor health
    beta_walk = base_beta_w
    if self.has_disability or self.health_status == 'poor':
        beta_walk = beta_walk * 2.0

    # Wait time coefficient (not in centralized, but reasonable)
    beta_wait = beta_time * 1.5

    return {
        'beta_cost': beta_cost,
        'beta_time': beta_time,
        'beta_walk': beta_walk,
        'beta_wait': beta_wait,
        'beta_affordability': base_beta_a,
        'alpha': alpha,
        'beta_reliability': 0.5,  # Keep from decentralized
        # ASC values - use centralized values
        'asc_car': 0,
        'asc_bike': 0,
        'asc_bus': 0,
        'asc_train': 0,
        'asc_walk': 0,
        'asc_bundle': 8,  # MaaS bundle preference from centralized
        'asc_nft': 0
    }
```

### D.3 Alternative-Specific Constants (ASC)

**Centralized (`database_01.py`, lines 74-81):**
```python
ASC_VALUES = {
    'walk': 0,
    'bike': 0,
    'car': 0,
    'public': 0,
    'maas': 8,      # Strong preference for MaaS bundles
    'default': 0
}
```

**Decentralized:** Uses extreme negative values (see above)

#### Recommended Fix:
Already included in D.2 fix above.

### D.4 Penalty Coefficients

**Centralized (`database_01.py`, lines 29-33):**
```python
PENALTY_COEFFICIENTS = {
    'disability_bike_walk': 0.8,
    'age_health_bike_walk': 0.3,
    'no_tech_access_car_bike': 0.1
}
```

**Decentralized:** Penalties applied differently in utility calculation

#### Recommended Fix:
**Decentralized (`decentralized_commuter.py`):**
```python
# Add penalty coefficients as class attribute
self.penalty_coefficients = {
    'disability_bike_walk': 0.8,
    'age_health_bike_walk': 0.3,
    'no_tech_access_car_bike': 0.1
}

# Add penalty calculation method (matching centralized)
def calculate_penalty(self, gc, mode=''):
    penalty = 0
    if self.has_disability and mode in ['bike', 'walk']:
        penalty += self.penalty_coefficients['disability_bike_walk'] * gc
    if self.age >= 65 or self.health_status != 'good':
        if mode in ['bike', 'walk']:
            penalty += self.penalty_coefficients['age_health_bike_walk'] * gc
    if not self.tech_access and mode in ['car', 'bike']:
        penalty += self.penalty_coefficients['no_tech_access_car_bike'] * gc
    return penalty
```

### D.5 Affordability Thresholds

**Centralized (`database_01.py`, lines 51-53):**
```python
AFFORDABILITY_THRESHOLDS = {
    'low': 25, 'middle': 40, 'high': 130
}
```

**Decentralized:** Uses different logic in `_calculate_max_price()` (lines 939-993)

#### Recommended Fix:
**Decentralized (`decentralized_commuter.py`):**
```python
# Add as class attribute
self.affordability_thresholds = {
    'low': 25, 'middle': 40, 'high': 130
}

# Add affordability adjustment method (matching centralized)
def calculate_affordability_adjustment(self, price):
    threshold = self.affordability_thresholds.get(self.income_level, 40)
    if price > threshold:
        return 2 * price  # Significant adjustment to decrease utility
    else:
        return 0
```

---

## E. PROVIDER ATTRIBUTES

### E.1 Fleet Sizes and Pricing

| Provider | Centralized Capacity | Centralized Price | Decentralized Capacity | Decentralized Price | Status |
|----------|---------------------|-------------------|----------------------|-------------------|--------|
| **UberLike1** | 15 | 15.5 | 50 | 1.2 | ❌ MISMATCH |
| **UberLike2** | 19 | 16.5 | 30 | 1.0 | ❌ MISMATCH |
| **BikeShare1** | 10 | 2.5 | 10 | 0.5 | ⚠️ PRICE DIFF |
| **BikeShare2** | 12 | 3.0 | 8 | 0.4 | ❌ MISMATCH |
| **Bus** | N/A | 2.0-2.4 | 8/trip | 1.2 | ❌ MISMATCH |
| **Train** | N/A | 2.6-3.0 | 90/trip | 5.0 | ❌ MISMATCH |

#### Issues Identified:
1. **Drastically different capacities** - especially for car services
2. **Different pricing structures** - Centralized prices much higher
3. **Different PT fare structures** - Centralized has peak/off-peak, Decentralized doesn't

#### Recommended Fixes:

**Decentralized (`decentralized_abm_model.py`):**
```python
# Lines 39-52: Change default parameters
def __init__(self,
             ...
             uber_like1_capacity=15,   # Changed from 50
             uber_like1_price=15.5,    # Changed from 1.2
             uber_like2_capacity=19,   # Changed from 30
             uber_like2_price=16.5,    # Changed from 1.0
             bike_share1_capacity=10,  # Same
             bike_share1_price=2.5,    # Changed from 0.5
             bike_share2_capacity=12,  # Changed from 8
             bike_share2_price=3.0,    # Changed from 0.4
```

**Decentralized (`decentralized_provider.py`):**
```python
# Add peak/off-peak pricing for public transport
def get_current_fare(self, current_step):
    """Get fare based on peak/off-peak times."""
    time_of_day = current_step % 144
    is_peak = (36 <= time_of_day <= 60) or (90 <= time_of_day <= 114)

    if self.mode_type == 'bus':
        return 2.4 if is_peak else 2.0
    elif self.mode_type == 'train':
        return 3.0 if is_peak else 2.6
    else:
        return self.base_fare
```

### E.2 Dynamic Pricing

**Centralized (`database_01.py`, lines 117-121, 150-155):**
```python
DYNAMIC_MAAS_SURCHARGE_BASE_COEFFICIENTS = {
    'S_base': 0.02,  # Base surcharge (2%)
    'alpha': 0.10,   # Sensitivity coefficient
    'delta': 0.5
}

ALPHA_VALUES = {
    'UberLike1': 0.3,
    'UberLike2': 0.3,
    'BikeShare1': 0.25,
    'BikeShare2': 0.25
}
```

**Decentralized:** Uses AMM-style pricing in marketplace

#### Issues:
- Different pricing mechanisms (centralized uses demand-based, decentralized uses AMM)
- This is an **architectural difference** - may be acceptable

#### Recommendation:
Document as intentional architectural difference, but ensure base prices match.

---

## F. DECISION ALGORITHMS

### F.1 Mode Choice Model

**Both models use Multinomial Logit (MNL)** ✅

**Centralized (`agent_commuter_03.py`, lines 170-214):**
```python
def calculate_mode_choice_probabilities(self, travel_options, request_id):
    utilities = {}
    for mode, details in travel_options.items():
        utility, subsidy_amount = self.calculate_generalized_utility(price, time, mode, request_id)
        utilities[mode] = utility

    # Normalize and calculate probabilities
    max_utility = max(utilities.values())
    normalized_utilities = {mode: utility - max_utility for mode, utility in utilities.items()}
    sum_exp_utilities = sum(np.exp(utility) for utility in normalized_utilities.values())
    probabilities = {mode: np.exp(utility) / sum_exp_utilities
                    for mode, utility in normalized_utilities.items()}
```

**Decentralized (`decentralized_commuter.py`, lines 876-937):**
```python
def calculate_option_utility(self, option, request_id):
    # Similar structure but different coefficients
    utility = (
        asc +
        effective_beta_cost * cost +
        effective_beta_time * real_time +
        beta_walk * walk_time +
        effective_beta_wait * wait_time +
        coeffs['beta_reliability'] * reliability
    )
    # Adds random shock
    utility += random.gauss(0, 1.0)
```

#### Issues:
1. **Decentralized adds random shock** - introduces stochasticity
2. **Different utility formulations** (see D.2)
3. **Urgency factor in Decentralized** not in Centralized

#### Recommended Fix:
Align utility calculations as per D.2, remove or make optional the random shock.

---

## G. PRICING MECHANICS

### G.1 Base Pricing Summary

Already covered in E.1 - see provider pricing table.

### G.2 Price Update Functions

**Centralized:** Uses demand-capacity ratio with alpha sensitivity
**Decentralized:** Uses AMM (Automated Market Maker) for NFT marketplace

**Architectural Difference:** This is a core distinction between centralized optimization and decentralized market clearing. Should be preserved.

---

## M. OUTPUT CONSISTENCY

### M.1 Logging Variables

**Centralized:**
- Uses SQLAlchemy database (`service_provider_database.db`)
- Logs: `ServiceBookingLog`, `ShareServiceBookingLog`, `SubsidyUsageLog`
- Tracks: commuter_id, request_id, mode_id, provider_id, route_details, affected_steps

**Decentralized:**
- Uses blockchain interface + optional SQLite export
- Logs: booking_logs, detailed_logs, transaction_history
- Tracks: NFT transactions, marketplace activity, blockchain events

#### Issues:
1. **Different logging structures**
2. **Different storage mechanisms**
3. **Need common output format for comparison**

#### Recommended Fix:

**Add common CSV export to both models:**

```python
# Common output format for both models
def export_trip_level_data(self, filename="trip_data.csv"):
    """Export trip-level data in common format for comparison."""
    import csv

    with open(filename, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([
            'trip_id', 'commuter_id', 'origin_x', 'origin_y', 'dest_x', 'dest_y',
            'mode', 'provider', 'in_vehicle_time', 'waiting_time',
            'access_time', 'egress_time', 'total_time',
            'base_price', 'final_price', 'subsidy', 'generalized_cost',
            'trip_success', 'cancellation', 'rejection',
            'departure_time', 'arrival_time', 'income_level'
        ])

        # Populate from model-specific logs
        # ... implementation specific to each model

def export_agent_level_data(self, filename="agent_data.csv"):
    """Export agent-level daily data."""
    import csv

    with open(filename, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([
            'agent_id', 'income_level', 'age', 'has_disability',
            'trips_attempted', 'trips_completed', 'trips_abandoned',
            'total_travel_time', 'total_cost', 'total_subsidy',
            'consumer_surplus', 'mode_switches'
        ])

        # Populate from agents

def export_system_level_data(self, filename="system_data.csv"):
    """Export system-level metrics per timestep."""
    import csv

    with open(filename, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([
            'timestep', 'total_trips', 'completed_trips', 'failed_trips',
            'avg_travel_time', 'avg_price', 'total_subsidy',
            'car_mode_share', 'bike_mode_share', 'pt_mode_share', 'bundle_mode_share',
            'avg_congestion', 'low_income_trips', 'middle_income_trips', 'high_income_trips'
        ])

        # Populate from datacollector
```

### M.2 Output Metrics Alignment (Table 2)

| Level | Metric | Centralized | Decentralized | Status |
|-------|--------|-------------|---------------|--------|
| **Trip-level** | In-vehicle time | ✅ | ⚠️ | Need to extract |
| | Waiting time | ✅ | ⚠️ | Need to extract |
| | Total travel time | ✅ | ✅ | Match |
| | Price paid | ✅ | ✅ | Match |
| | Subsidy received | ✅ | ❌ | Missing |
| | Mode chosen | ✅ | ✅ | Match |
| | Trip success | ✅ | ✅ | Match |
| **Agent-level** | Trips completed | ✅ | ✅ | Match |
| | Consumer surplus | ❌ | ❌ | Missing both |
| **System-level** | Mode share | ✅ | ✅ | Match |
| | Avg travel time | ✅ | ✅ | Match |
| | Congestion | ✅ | ⚠️ | Different calc |

---

## SUMMARY OF CRITICAL MISMATCHES

### Priority 1 - CRITICAL (Must Fix)

1. **Grid Size:** 85×85 vs 25×25
2. **Population:** 130 vs 20 commuters
3. **Income Distribution:** [0.5, 0.3, 0.2] vs [0.3, 0.5, 0.2]
4. **BPR Parameters:** α=0.03/β=1.5 vs α=0.15/β=4.0
5. **Utility Coefficients:** Completely different structures
6. **ASC Values:** 0 vs -1,000,000 (test code in decentralized)
7. **VOT:** 5/10/20 vs 0.13/0.25/0.50
8. **Provider Capacities:** 15/19 vs 50/30 for cars
9. **Provider Prices:** 15.5/16.5 vs 1.2/1.0 for cars
10. **Public Transport Network:** Detailed stations vs hub-spoke
11. **Random Seeds:** Not set in either model
12. **Simulation Steps:** 120 vs 100

### Priority 2 - HIGH (Should Fix)

1. **Background Traffic:** 120 vehicles vs none
2. **Routing Algorithm:** Sophisticated vs simplified
3. **Transfer Times:** Defined vs not defined
4. **Peak/Off-peak Pricing:** Yes vs no for PT
5. **Demographic Weights:** All differ slightly
6. **Age Distribution:** Different brackets

### Priority 3 - MEDIUM (Nice to Fix)

1. **Penalty Coefficients:** Different application
2. **Affordability Thresholds:** Different logic
3. **Output Logging:** Different structures
4. **Random Shock in Utility:** Present vs absent

---

## RECOMMENDED CALIBRATION SEQUENCE

### Phase 1: Foundation (Week 1)
1. ✅ Set common random seeds
2. ✅ Align grid size to 85×85
3. ✅ Align population to 130 commuters
4. ✅ Align income/demographic distributions
5. ✅ Align simulation steps to 120

### Phase 2: Network & Routing (Week 2)
1. ✅ Import centralized PT network to decentralized
2. ✅ Implement find_optimal_route in decentralized
3. ✅ Add transfer times
4. ✅ Align BPR parameters
5. ✅ Add background traffic

### Phase 3: Agent Behavior (Week 3)
1. ✅ Align VOT values
2. ✅ Align utility coefficients
3. ✅ Align ASC values
4. ✅ Align penalty coefficients
5. ✅ Align affordability thresholds

### Phase 4: Providers (Week 4)
1. ✅ Align fleet capacities
2. ✅ Align base prices
3. ✅ Add peak/off-peak PT pricing
4. ✅ Verify dynamic pricing (document differences)

### Phase 5: Validation (Week 5)
1. ✅ Implement common output exporters
2. ✅ Run both models with identical seeds
3. ✅ Compare outputs across all Table 2 metrics
4. ✅ Document remaining architectural differences
5. ✅ Generate validation report

---

## CODE CHANGE SUMMARY

### Files to Modify in Decentralized Model

1. **`decentralized_abm_model.py`**
   - Grid size: 25→85
   - Population: 20→130
   - Income weights: [0.3,0.5,0.2]→[0.5,0.3,0.2]
   - Health weights: [0.8,0.2]→[0.9,0.1]
   - Payment weights: [0.7,0.3]→[0.8,0.2]
   - Disability weights: [0.1,0.9]→[0.2,0.8]
   - Tech access: [0.85,0.15]→[0.95,0.05]
   - Age distribution: Match centralized
   - Provider capacities: Match centralized
   - Provider prices: Match centralized
   - BPR parameters: α=0.15→0.03, β=4.0→1.5
   - Add background traffic
   - Import PT network from centralized
   - Add random seed initialization

2. **`decentralized_commuter.py`**
   - VOT: 0.13/0.25/0.50→5/10/20
   - Utility coefficients: Complete restructure
   - ASC values: -1000000→0 (remove test code)
   - Add penalty coefficients
   - Add affordability thresholds
   - Remove/make optional random shock

3. **`decentralized_provider.py`**
   - Add peak/off-peak pricing for PT

4. **`run_decentralized_model.py`**
   - Default steps: 100→120
   - Default commuters: 20→130

5. **New file: `common_outputs.py`**
   - Add common export functions for both models

### Files to Modify in Centralized Model

1. **`database_01.py`**
   - Add RANDOM_SEED = 42
   - Add TIME_STEP_MINUTES = 10
   - Add STEPS_PER_DAY = 144

2. **`agent_MaaS_03.py`** or main runner
   - Set random.seed(RANDOM_SEED)
   - Set np.random.seed(RANDOM_SEED)

3. **New file: `common_outputs.py`**
   - Add common export functions

---

## TESTING PROTOCOL

After implementing changes:

```python
# Test script for both models
import random
import numpy as np

SEED = 42
random.seed(SEED)
np.random.seed(SEED)

# Run centralized
centralized_model = MaaSCentralized(
    num_commuters=130,
    grid_width=85,
    grid_height=85,
    simulation_steps=120
)
centralized_model.run(120)
centralized_model.export_trip_level_data("centralized_trips.csv")
centralized_model.export_system_level_data("centralized_system.csv")

# Reset seeds
random.seed(SEED)
np.random.seed(SEED)

# Run decentralized
decentralized_model = DecentralizedMaaSModel(
    num_commuters=130,
    grid_width=85,
    grid_height=85
)
for i in range(120):
    decentralized_model.step()
decentralized_model.export_trip_level_data("decentralized_trips.csv")
decentralized_model.export_system_level_data("decentralized_system.csv")

# Compare outputs
import pandas as pd
cent_trips = pd.read_csv("centralized_trips.csv")
decent_trips = pd.read_csv("decentralized_trips.csv")

print("Mode Share Comparison:")
print("Centralized:", cent_trips['mode'].value_counts(normalize=True))
print("Decentralized:", decent_trips['mode'].value_counts(normalize=True))

print("\nAverage Travel Time:")
print("Centralized:", cent_trips['total_time'].mean())
print("Decentralized:", decent_trips['total_time'].mean())
```

---

## CONCLUSION

The two models currently have **significant misalignments** across nearly all categories in Table 1. The most critical issues are:

1. **Different scales** (grid size, population)
2. **Different behavioral parameters** (VOT, utility coefficients, ASC)
3. **Different network structures** (PT routes)
4. **Different congestion models** (BPR parameters)

**Estimated effort:** 4-5 weeks of full-time development to fully calibrate.

**Recommendation:** Follow the phased approach above, prioritizing Critical fixes first. After Phase 3, the models should produce comparable results for non-market-clearing aspects.

**Architectural differences to preserve:**
- Centralized optimization vs decentralized market clearing
- NFT marketplace vs direct allocation
- Blockchain integration (decentralized only)

These differences are intentional and should be documented rather than eliminated.

---

## APPENDIX: Quick Reference Tables

### Parameter Quick Reference

| Parameter | Centralized Value | Decentralized Current | Decentralized Target |
|-----------|------------------|---------------------|---------------------|
| Grid Size | 85×85 | 25×25 | 85×85 |
| Commuters | 130 | 20 | 130 |
| Steps | 120 | 100 | 120 |
| BPR α | 0.03 | 0.15 | 0.03 |
| BPR β | 1.5 | 4.0 | 1.5 |
| VOT Low | 5 | 0.13 | 5 |
| VOT Mid | 10 | 0.25 | 10 |
| VOT High | 20 | 0.50 | 20 |
| Uber1 Cap | 15 | 50 | 15 |
| Uber1 Price | 15.5 | 1.2 | 15.5 |

---

**Report Generated:** 2026-01-20
**Models Analyzed:**
- Centralized: `ABM_ETOP_framework` (commit: latest)
- Decentralized: `maas_decentralised_with_market` (commit: latest)


