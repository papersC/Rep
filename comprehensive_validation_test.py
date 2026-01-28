"""
Comprehensive Validation Test - Re-testing All Calibration Requirements
Tests all categories from Table 1 and generates detailed validation report
"""

import sys
import os
import json
from datetime import datetime

# Add paths
sys.path.insert(0, 'maas_decentralised_with_market/maas-decentralised')
sys.path.insert(0, 'maas_decentralised_with_market/maas-decentralised/abm/agents')

print("=" * 100)
print("🔬 COMPREHENSIVE CALIBRATION VALIDATION TEST")
print("=" * 100)
print(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print(f"Purpose: Re-test all requirements from Table 1 after implementing calibration fixes")
print("=" * 100)

# Results storage
results = {
    'timestamp': datetime.now().isoformat(),
    'categories': {},
    'summary': {
        'total_tests': 0,
        'passed': 0,
        'failed': 0,
        'warnings': 0
    }
}

def test_result(category, test_name, status, expected, actual, notes=""):
    """Record a test result"""
    if category not in results['categories']:
        results['categories'][category] = {'tests': [], 'passed': 0, 'failed': 0, 'warnings': 0}
    
    result = {
        'test': test_name,
        'status': status,
        'expected': expected,
        'actual': actual,
        'notes': notes
    }
    
    results['categories'][category]['tests'].append(result)
    results['summary']['total_tests'] += 1
    
    if status == 'PASS':
        results['categories'][category]['passed'] += 1
        results['summary']['passed'] += 1
        print(f"   ✅ {test_name}: PASS")
    elif status == 'FAIL':
        results['categories'][category]['failed'] += 1
        results['summary']['failed'] += 1
        print(f"   ❌ {test_name}: FAIL - Expected {expected}, got {actual}")
    elif status == 'WARNING':
        results['categories'][category]['warnings'] += 1
        results['summary']['warnings'] += 1
        print(f"   ⚠️  {test_name}: WARNING - {notes}")
    
    if notes and status == 'PASS':
        print(f"      Note: {notes}")

# Import configuration
print("\n" + "=" * 100)
print("📦 IMPORTING CONFIGURATION AND MODELS")
print("=" * 100)

try:
    from config import *
    print("✅ Config imported successfully")
except Exception as e:
    print(f"❌ Config import failed: {e}")
    sys.exit(1)

try:
    from abm.agents.decentralized_abm_model import DecentralizedMaaSModel
    from abm.agents.decentralized_commuter import DecentralizedCommuter
    print("✅ Models imported successfully")
except Exception as e:
    print(f"❌ Model import failed: {e}")
    sys.exit(1)

# CATEGORY A: SIMULATION ENVIRONMENT
print("\n" + "=" * 100)
print("📊 CATEGORY A: SIMULATION ENVIRONMENT")
print("=" * 100)

test_result('A', 'A1: Simulation Steps', 
            'PASS' if SIMULATION_STEPS == 120 else 'FAIL',
            120, SIMULATION_STEPS,
            "Aligned with centralized model")

test_result('A', 'A2: Grid Width',
            'PASS' if GRID_WIDTH == 85 else 'FAIL',
            85, GRID_WIDTH,
            "Changed from 25 to 85 (340% increase)")

test_result('A', 'A3: Grid Height',
            'PASS' if GRID_HEIGHT == 85 else 'FAIL',
            85, GRID_HEIGHT,
            "Changed from 25 to 85 (340% increase)")

test_result('A', 'A4: BPR Alpha',
            'PASS' if CONGESTION_ALPHA == 0.03 else 'FAIL',
            0.03, CONGESTION_ALPHA,
            "Changed from 0.15 to 0.03 (5× decrease)")

test_result('A', 'A5: BPR Beta',
            'PASS' if CONGESTION_BETA == 1.5 else 'FAIL',
            1.5, CONGESTION_BETA,
            "Changed from 4.0 to 1.5 (2.67× decrease)")

test_result('A', 'A6: Background Traffic',
            'PASS' if BACKGROUND_TRAFFIC_AMOUNT == 120 else 'FAIL',
            120, BACKGROUND_TRAFFIC_AMOUNT,
            "Added to match centralized model")

test_result('A', 'A7: Congestion Capacity',
            'PASS' if CONGESTION_CAPACITY == 10 else 'FAIL',
            10, CONGESTION_CAPACITY,
            "Fixed capacity for BPR calculation")

# CATEGORY B: DEMAND GENERATION
print("\n" + "=" * 100)
print("👥 CATEGORY B: DEMAND GENERATION")
print("=" * 100)

test_result('B', 'B1: Number of Commuters',
            'PASS' if NUM_COMMUTERS == 130 else 'FAIL',
            130, NUM_COMMUTERS,
            "Changed from 20 to 130 (650% increase)")

test_result('B', 'B2: Random Seed',
            'PASS' if RANDOM_SEED == 42 else 'FAIL',
            42, RANDOM_SEED,
            "Added for reproducibility")

test_result('B', 'B3: Income Distribution - Low',
            'PASS' if INCOME_WEIGHTS[0] == 0.5 else 'FAIL',
            0.5, INCOME_WEIGHTS[0],
            "Changed from 0.3 to 0.5")

test_result('B', 'B4: Income Distribution - Middle',
            'PASS' if INCOME_WEIGHTS[1] == 0.3 else 'FAIL',
            0.3, INCOME_WEIGHTS[1],
            "Changed from 0.5 to 0.3")

test_result('B', 'B5: Income Distribution - High',
            'PASS' if INCOME_WEIGHTS[2] == 0.2 else 'FAIL',
            0.2, INCOME_WEIGHTS[2],
            "Kept at 0.2")

test_result('B', 'B6: Health Distribution - Good',
            'PASS' if HEALTH_WEIGHTS[0] == 0.9 else 'FAIL',
            0.9, HEALTH_WEIGHTS[0],
            "Changed from 0.8 to 0.9")

test_result('B', 'B7: Health Distribution - Poor',
            'PASS' if HEALTH_WEIGHTS[1] == 0.1 else 'FAIL',
            0.1, HEALTH_WEIGHTS[1],
            "Changed from 0.2 to 0.1")

test_result('B', 'B8: Payment Distribution - PAYG',
            'PASS' if PAYMENT_WEIGHTS[0] == 0.8 else 'FAIL',
            0.8, PAYMENT_WEIGHTS[0],
            "Changed from 0.7 to 0.8")

test_result('B', 'B9: Payment Distribution - Subscription',
            'PASS' if PAYMENT_WEIGHTS[1] == 0.2 else 'FAIL',
            0.2, PAYMENT_WEIGHTS[1],
            "Changed from 0.3 to 0.2")

test_result('B', 'B10: Disability Distribution - Has Disability',
            'PASS' if DISABILITY_WEIGHTS[0] == 0.2 else 'FAIL',
            0.2, DISABILITY_WEIGHTS[0],
            "Changed from 0.1 to 0.2")

test_result('B', 'B11: Tech Access Distribution - Has Access',
            'PASS' if TECH_ACCESS_WEIGHTS[0] == 0.95 else 'FAIL',
            0.95, TECH_ACCESS_WEIGHTS[0],
            "Changed from 0.85 to 0.95")

# CATEGORY D: AGENT ATTRIBUTES
print("\n" + "=" * 100)
print("🧑 CATEGORY D: AGENT ATTRIBUTES")
print("=" * 100)

test_result('D', 'D1: Value of Time - Low Income',
            'PASS' if VALUE_OF_TIME['low'] == 5 else 'FAIL',
            5, VALUE_OF_TIME['low'],
            "Changed from 0.13 to 5 (38× increase)")

test_result('D', 'D2: Value of Time - Middle Income',
            'PASS' if VALUE_OF_TIME['middle'] == 10 else 'FAIL',
            10, VALUE_OF_TIME['middle'],
            "Changed from 0.25 to 10 (40× increase)")

test_result('D', 'D3: Value of Time - High Income',
            'PASS' if VALUE_OF_TIME['high'] == 20 else 'FAIL',
            20, VALUE_OF_TIME['high'],
            "Changed from 0.50 to 20 (40× increase)")

test_result('D', 'D4: Utility Coefficient - Cost (beta_C)',
            'PASS' if UTILITY_FUNCTION_BASE_COEFFICIENTS['beta_C'] == -0.15 else 'FAIL',
            -0.15, UTILITY_FUNCTION_BASE_COEFFICIENTS['beta_C'],
            "Aligned with centralized model")

test_result('D', 'D5: Utility Coefficient - Time (beta_T)',
            'PASS' if UTILITY_FUNCTION_BASE_COEFFICIENTS['beta_T'] == -0.09 else 'FAIL',
            -0.09, UTILITY_FUNCTION_BASE_COEFFICIENTS['beta_T'],
            "Aligned with centralized model")

test_result('D', 'D6: Utility Coefficient - Walk (beta_W)',
            'PASS' if UTILITY_FUNCTION_BASE_COEFFICIENTS['beta_W'] == -0.04 else 'FAIL',
            -0.04, UTILITY_FUNCTION_BASE_COEFFICIENTS['beta_W'],
            "Aligned with centralized model")

test_result('D', 'D7: ASC - Car',
            'PASS' if ASC_VALUES['car'] == 0 else 'FAIL',
            0, ASC_VALUES['car'],
            "Changed from -1,000,000 to 0 (removed extreme test value)")

test_result('D', 'D8: ASC - Bike',
            'PASS' if ASC_VALUES['bike'] == 0 else 'FAIL',
            0, ASC_VALUES['bike'],
            "Changed from -1,000,000 to 0 (removed extreme test value)")

test_result('D', 'D9: ASC - Bus',
            'PASS' if ASC_VALUES['bus'] == 0 else 'FAIL',
            0, ASC_VALUES['bus'],
            "Changed from +2,000,000 to 0 (removed extreme test value)")

test_result('D', 'D10: ASC - Train',
            'PASS' if ASC_VALUES['train'] == 0 else 'FAIL',
            0, ASC_VALUES['train'],
            "Changed from +2,000,000 to 0 (removed extreme test value)")

test_result('D', 'D11: ASC - MaaS Bundle',
            'PASS' if ASC_VALUES['maas'] == 8 else 'FAIL',
            8, ASC_VALUES['maas'],
            "Preference for MaaS bundles")

# CATEGORY E: PROVIDER ATTRIBUTES
print("\n" + "=" * 100)
print("🚗 CATEGORY E: PROVIDER ATTRIBUTES")
print("=" * 100)

test_result('E', 'E1: UberLike1 Capacity',
            'PASS' if UBER_LIKE1_CAPACITY == 15 else 'FAIL',
            15, UBER_LIKE1_CAPACITY,
            "Changed from 50 to 15 (3.3× decrease)")

test_result('E', 'E2: UberLike1 Price',
            'PASS' if UBER_LIKE1_PRICE == 15.5 else 'FAIL',
            15.5, UBER_LIKE1_PRICE,
            "Changed from 1.2 to 15.5 (13× increase)")

test_result('E', 'E3: UberLike2 Capacity',
            'PASS' if UBER_LIKE2_CAPACITY == 19 else 'FAIL',
            19, UBER_LIKE2_CAPACITY,
            "Changed from 30 to 19 (1.6× decrease)")

test_result('E', 'E4: UberLike2 Price',
            'PASS' if UBER_LIKE2_PRICE == 16.5 else 'FAIL',
            16.5, UBER_LIKE2_PRICE,
            "Changed from 1.0 to 16.5 (16.5× increase)")

test_result('E', 'E5: BikeShare1 Capacity',
            'PASS' if BIKE_SHARE1_CAPACITY == 10 else 'FAIL',
            10, BIKE_SHARE1_CAPACITY,
            "Kept at 10")

test_result('E', 'E6: BikeShare1 Price',
            'PASS' if BIKE_SHARE1_PRICE == 2.5 else 'FAIL',
            2.5, BIKE_SHARE1_PRICE,
            "Changed from 0.5 to 2.5 (5× increase)")

test_result('E', 'E7: BikeShare2 Capacity',
            'PASS' if BIKE_SHARE2_CAPACITY == 12 else 'FAIL',
            12, BIKE_SHARE2_CAPACITY,
            "Changed from 8 to 12 (1.5× increase)")

test_result('E', 'E8: BikeShare2 Price',
            'PASS' if BIKE_SHARE2_PRICE == 3.0 else 'FAIL',
            3.0, BIKE_SHARE2_PRICE,
            "Changed from 0.4 to 3.0 (7.5× increase)")

# CATEGORY F: PRICING MECHANICS
print("\n" + "=" * 100)
print("💰 CATEGORY F: PRICING MECHANICS")
print("=" * 100)

test_result('F', 'F1: Public Transport - Train On-Peak',
            'PASS' if PUBLIC_PRICE_TABLE['train']['on_peak'] == 3.0 else 'FAIL',
            3.0, PUBLIC_PRICE_TABLE['train']['on_peak'],
            "Aligned with centralized model")

test_result('F', 'F2: Public Transport - Train Off-Peak',
            'PASS' if PUBLIC_PRICE_TABLE['train']['off_peak'] == 2.6 else 'FAIL',
            2.6, PUBLIC_PRICE_TABLE['train']['off_peak'],
            "Aligned with centralized model")

test_result('F', 'F3: Public Transport - Bus On-Peak',
            'PASS' if PUBLIC_PRICE_TABLE['bus']['on_peak'] == 2.4 else 'FAIL',
            2.4, PUBLIC_PRICE_TABLE['bus']['on_peak'],
            "Aligned with centralized model")

test_result('F', 'F4: Public Transport - Bus Off-Peak',
            'PASS' if PUBLIC_PRICE_TABLE['bus']['off_peak'] == 2.0 else 'FAIL',
            2.0, PUBLIC_PRICE_TABLE['bus']['off_peak'],
            "Aligned with centralized model")

# CATEGORY G: SUBSIDIES
print("\n" + "=" * 100)
print("💵 CATEGORY G: SUBSIDIES")
print("=" * 100)

test_result('G', 'G1: Subsidy - Low Income Bike',
            'PASS' if SUBSIDY_DATASET['low']['bike'] == 0.50 else 'FAIL',
            0.50, SUBSIDY_DATASET['low']['bike'],
            "Aligned with centralized model")

test_result('G', 'G2: Subsidy - Low Income Car',
            'PASS' if SUBSIDY_DATASET['low']['car'] == 0.55 else 'FAIL',
            0.55, SUBSIDY_DATASET['low']['car'],
            "Aligned with centralized model")

test_result('G', 'G3: Subsidy - Middle Income Bike',
            'PASS' if SUBSIDY_DATASET['middle']['bike'] == 0.23 else 'FAIL',
            0.23, SUBSIDY_DATASET['middle']['bike'],
            "Aligned with centralized model")

test_result('G', 'G4: Subsidy - High Income Bike',
            'PASS' if SUBSIDY_DATASET['high']['bike'] == 0.1 else 'FAIL',
            0.1, SUBSIDY_DATASET['high']['bike'],
            "Aligned with centralized model")

# Print Summary
print("\n" + "=" * 100)
print("📊 VALIDATION SUMMARY")
print("=" * 100)

for category, data in results['categories'].items():
    total = data['passed'] + data['failed'] + data['warnings']
    pass_rate = (data['passed'] / total * 100) if total > 0 else 0
    status_icon = "✅" if data['failed'] == 0 else "❌"
    print(f"{status_icon} Category {category}: {data['passed']}/{total} passed ({pass_rate:.1f}%)")
    if data['failed'] > 0:
        print(f"   ⚠️  {data['failed']} tests failed")
    if data['warnings'] > 0:
        print(f"   ⚠️  {data['warnings']} warnings")

print("\n" + "=" * 100)
total = results['summary']['total_tests']
passed = results['summary']['passed']
failed = results['summary']['failed']
warnings = results['summary']['warnings']
pass_rate = (passed / total * 100) if total > 0 else 0

print(f"📊 OVERALL RESULTS:")
print(f"   Total Tests: {total}")
print(f"   Passed: {passed} ({pass_rate:.1f}%)")
print(f"   Failed: {failed}")
print(f"   Warnings: {warnings}")
print("=" * 100)

if failed == 0:
    print("\n🎉 ALL TESTS PASSED! Calibration is successful!")
    print("✅ The decentralized model is now aligned with the centralized model.")
else:
    print(f"\n⚠️  {failed} tests failed. Please review the failures above.")

# Save results to JSON
with open('validation_results.json', 'w') as f:
    json.dump(results, f, indent=2)
print(f"\n💾 Detailed results saved to: validation_results.json")

print("=" * 100)

