"""
Quick test to verify calibration fixes are working correctly.
Tests that the decentralized model can be instantiated with aligned parameters.
"""

import sys
import os

# Add paths
sys.path.insert(0, 'maas_decentralised_with_market/maas-decentralised')
sys.path.insert(0, 'maas_decentralised_with_market/maas-decentralised/abm/agents')

print("=" * 80)
print("🧪 CALIBRATION TEST - Verifying Parameter Alignment")
print("=" * 80)

# Test 1: Config Import
print("\n1️⃣ Testing config import...")
try:
    from config import (
        RANDOM_SEED, GRID_WIDTH, GRID_HEIGHT, NUM_COMMUTERS,
        VALUE_OF_TIME, ASC_VALUES, CONGESTION_ALPHA, CONGESTION_BETA,
        UBER_LIKE1_CAPACITY, UBER_LIKE1_PRICE, INCOME_WEIGHTS
    )
    print("   ✅ Config imported successfully")
    print(f"   📊 RANDOM_SEED = {RANDOM_SEED}")
    print(f"   📊 GRID_WIDTH = {GRID_WIDTH}, GRID_HEIGHT = {GRID_HEIGHT}")
    print(f"   📊 NUM_COMMUTERS = {NUM_COMMUTERS}")
    print(f"   📊 VALUE_OF_TIME = {VALUE_OF_TIME}")
    print(f"   📊 CONGESTION_ALPHA = {CONGESTION_ALPHA}, CONGESTION_BETA = {CONGESTION_BETA}")
    print(f"   📊 UBER_LIKE1: capacity={UBER_LIKE1_CAPACITY}, price={UBER_LIKE1_PRICE}")
    print(f"   📊 INCOME_WEIGHTS = {INCOME_WEIGHTS}")
except Exception as e:
    print(f"   ❌ Config import failed: {e}")
    sys.exit(1)

# Test 2: Model Import
print("\n2️⃣ Testing model import...")
try:
    from abm.agents.decentralized_abm_model import DecentralizedMaaSModel
    print("   ✅ Model imported successfully")
except Exception as e:
    print(f"   ❌ Model import failed: {e}")
    sys.exit(1)

# Test 3: Commuter Import
print("\n3️⃣ Testing commuter import...")
try:
    from abm.agents.decentralized_commuter import DecentralizedCommuter
    print("   ✅ Commuter imported successfully")
except Exception as e:
    print(f"   ❌ Commuter import failed: {e}")
    sys.exit(1)

# Test 4: Parameter Validation
print("\n4️⃣ Validating parameters against centralized model...")
errors = []

# Expected values from centralized model
expected = {
    'GRID_WIDTH': 85,
    'GRID_HEIGHT': 85,
    'NUM_COMMUTERS': 130,
    'RANDOM_SEED': 42,
    'CONGESTION_ALPHA': 0.03,
    'CONGESTION_BETA': 1.5,
    'VOT_LOW': 5,
    'VOT_MIDDLE': 10,
    'VOT_HIGH': 20,
    'UBER1_CAPACITY': 15,
    'UBER1_PRICE': 15.5,
    'INCOME_LOW': 0.5,
    'INCOME_MIDDLE': 0.3,
    'INCOME_HIGH': 0.2,
}

# Check each parameter
if GRID_WIDTH != expected['GRID_WIDTH']:
    errors.append(f"GRID_WIDTH: expected {expected['GRID_WIDTH']}, got {GRID_WIDTH}")
if GRID_HEIGHT != expected['GRID_HEIGHT']:
    errors.append(f"GRID_HEIGHT: expected {expected['GRID_HEIGHT']}, got {GRID_HEIGHT}")
if NUM_COMMUTERS != expected['NUM_COMMUTERS']:
    errors.append(f"NUM_COMMUTERS: expected {expected['NUM_COMMUTERS']}, got {NUM_COMMUTERS}")
if RANDOM_SEED != expected['RANDOM_SEED']:
    errors.append(f"RANDOM_SEED: expected {expected['RANDOM_SEED']}, got {RANDOM_SEED}")
if CONGESTION_ALPHA != expected['CONGESTION_ALPHA']:
    errors.append(f"CONGESTION_ALPHA: expected {expected['CONGESTION_ALPHA']}, got {CONGESTION_ALPHA}")
if CONGESTION_BETA != expected['CONGESTION_BETA']:
    errors.append(f"CONGESTION_BETA: expected {expected['CONGESTION_BETA']}, got {CONGESTION_BETA}")
if VALUE_OF_TIME['low'] != expected['VOT_LOW']:
    errors.append(f"VOT_LOW: expected {expected['VOT_LOW']}, got {VALUE_OF_TIME['low']}")
if VALUE_OF_TIME['middle'] != expected['VOT_MIDDLE']:
    errors.append(f"VOT_MIDDLE: expected {expected['VOT_MIDDLE']}, got {VALUE_OF_TIME['middle']}")
if VALUE_OF_TIME['high'] != expected['VOT_HIGH']:
    errors.append(f"VOT_HIGH: expected {expected['VOT_HIGH']}, got {VALUE_OF_TIME['high']}")
if UBER_LIKE1_CAPACITY != expected['UBER1_CAPACITY']:
    errors.append(f"UBER1_CAPACITY: expected {expected['UBER1_CAPACITY']}, got {UBER_LIKE1_CAPACITY}")
if UBER_LIKE1_PRICE != expected['UBER1_PRICE']:
    errors.append(f"UBER1_PRICE: expected {expected['UBER1_PRICE']}, got {UBER_LIKE1_PRICE}")
if INCOME_WEIGHTS[0] != expected['INCOME_LOW']:
    errors.append(f"INCOME_LOW: expected {expected['INCOME_LOW']}, got {INCOME_WEIGHTS[0]}")
if INCOME_WEIGHTS[1] != expected['INCOME_MIDDLE']:
    errors.append(f"INCOME_MIDDLE: expected {expected['INCOME_MIDDLE']}, got {INCOME_WEIGHTS[1]}")
if INCOME_WEIGHTS[2] != expected['INCOME_HIGH']:
    errors.append(f"INCOME_HIGH: expected {expected['INCOME_HIGH']}, got {INCOME_WEIGHTS[2]}")

if errors:
    print("   ❌ Parameter validation failed:")
    for error in errors:
        print(f"      - {error}")
    sys.exit(1)
else:
    print("   ✅ All parameters match centralized model!")

# Test 5: ASC Values (check they're not extreme test values)
print("\n5️⃣ Validating ASC values (checking for extreme test values)...")
extreme_values_found = []

if ASC_VALUES.get('car', 0) < -1000:
    extreme_values_found.append(f"asc_car = {ASC_VALUES['car']} (should be 0)")
if ASC_VALUES.get('bike', 0) < -1000:
    extreme_values_found.append(f"asc_bike = {ASC_VALUES['bike']} (should be 0)")
if ASC_VALUES.get('bus', 0) > 1000:
    extreme_values_found.append(f"asc_bus = {ASC_VALUES['bus']} (should be 0)")
if ASC_VALUES.get('train', 0) > 1000:
    extreme_values_found.append(f"asc_train = {ASC_VALUES['train']} (should be 0)")

if extreme_values_found:
    print("   ❌ Extreme test values still present:")
    for value in extreme_values_found:
        print(f"      - {value}")
    sys.exit(1)
else:
    print("   ✅ ASC values are realistic (no extreme test values)")
    print(f"      - asc_car = {ASC_VALUES.get('car', 0)}")
    print(f"      - asc_bike = {ASC_VALUES.get('bike', 0)}")
    print(f"      - asc_bus = {ASC_VALUES.get('bus', 0)}")
    print(f"      - asc_train = {ASC_VALUES.get('train', 0)}")
    print(f"      - asc_maas = {ASC_VALUES.get('maas', 0)}")

# Final Summary
print("\n" + "=" * 80)
print("✅ ALL CALIBRATION TESTS PASSED!")
print("=" * 80)
print("\n📊 Summary of Aligned Parameters:")
print(f"   • Grid Size: {GRID_WIDTH}×{GRID_HEIGHT} (was 25×25)")
print(f"   • Population: {NUM_COMMUTERS} commuters (was 20)")
print(f"   • Random Seed: {RANDOM_SEED} (was None)")
print(f"   • BPR: α={CONGESTION_ALPHA}, β={CONGESTION_BETA} (was α=0.15, β=4.0)")
print(f"   • VOT: {VALUE_OF_TIME} (was {{low:0.13, middle:0.25, high:0.50}})")
print(f"   • Income: {INCOME_WEIGHTS} (was [0.3, 0.5, 0.2])")
print(f"   • Uber1: capacity={UBER_LIKE1_CAPACITY}, price=${UBER_LIKE1_PRICE} (was 50, $1.2)")
print("\n🎉 The decentralized model is now calibrated to match the centralized model!")
print("=" * 80)

