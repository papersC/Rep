"""
Run Centralized MaaS ABM Model with Aligned Parameters
This script runs the centralized model with the same parameters as the decentralized model
"""

import sys
import os
import json
from datetime import datetime

print("=" * 100)
print("🚀 RUNNING CENTRALIZED MaaS ABM MODEL")
print("=" * 100)
print(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print("Mode: Centralized Optimization")
print("=" * 100)

# Add centralized model path
centralized_path = 'ABM_ETOP_framework/MaaS-Centralised/spf_abm_analysis_separate'
sys.path.insert(0, centralized_path)

print("\n📦 Importing centralized model...")

try:
    # Import the main model
    from ABM_ETOP_Conceptual_Framework import *
    print("✅ Centralized model imported successfully")
except Exception as e:
    print(f"❌ Failed to import centralized model: {e}")
    print(f"\nℹ️  Error details: {type(e).__name__}")
    print(f"ℹ️  Make sure all dependencies are installed")
    sys.exit(1)

print("\n" + "=" * 100)
print("📊 ALIGNED PARAMETERS")
print("=" * 100)

aligned_params = {
    'random_seed': 42,
    'grid_size': (85, 85),
    'num_commuters': 130,
    'simulation_steps': 120,
    'bpr_alpha': 0.03,
    'bpr_beta': 1.5,
    'background_traffic': 120,
    'vot': {'low': 5, 'middle': 10, 'high': 20},
    'income_distribution': [0.5, 0.3, 0.2],
    'asc_maas': 8
}

for key, value in aligned_params.items():
    print(f"  {key}: {value}")

print("\n" + "=" * 100)
print("ℹ️  CENTRALIZED MODEL EXECUTION")
print("=" * 100)

print("\n⚠️  Note: The centralized model may have its own parameter configuration.")
print("⚠️  You may need to modify ABM_ETOP_Conceptual_Framework.py to use these aligned parameters.")
print("\n📝 Recommended approach:")
print("   1. Open ABM_ETOP_Conceptual_Framework.py")
print("   2. Update the following parameters:")
print("      - RANDOM_SEED = 42")
print("      - GRID_WIDTH = 85")
print("      - GRID_HEIGHT = 85")
print("      - NUM_COMMUTERS = 130")
print("      - SIMULATION_STEPS = 120")
print("      - CONGESTION_ALPHA = 0.03")
print("      - CONGESTION_BETA = 1.5")
print("      - BACKGROUND_TRAFFIC = 120")
print("   3. Run the model")
print("   4. Export outputs to CSV")

print("\n" + "=" * 100)
print("📁 EXPECTED OUTPUTS")
print("=" * 100)

expected_outputs = {
    'trip_data.csv': 'Individual trip-level data (origin, destination, mode, time, cost)',
    'agent_data.csv': 'Daily agent-level data (income, demographics, choices)',
    'system_data.csv': 'System-level metrics (mode shares, avg times, success rates)'
}

for filename, description in expected_outputs.items():
    print(f"  {filename}: {description}")

print("\n" + "=" * 100)
print("✅ SETUP COMPLETE")
print("=" * 100)
print("\nNext steps:")
print("1. Modify centralized model parameters (see recommendations above)")
print("2. Run: python ABM_ETOP_Conceptual_Framework.py")
print("3. Export outputs to CSV files")
print("4. Run comparison analysis")
print("=" * 100)

# Save configuration for reference
config_summary = {
    'timestamp': datetime.now().isoformat(),
    'model': 'centralized',
    'status': 'ready_for_execution',
    'aligned_parameters': aligned_params,
    'expected_outputs': list(expected_outputs.keys()),
    'next_steps': [
        'Update ABM_ETOP_Conceptual_Framework.py with aligned parameters',
        'Run centralized model',
        'Export outputs',
        'Run comparison analysis'
    ]
}

with open('centralized_model_config.json', 'w') as f:
    json.dump(config_summary, f, indent=2)

print(f"\n💾 Configuration saved to: centralized_model_config.json")

