"""
Compare Outputs from Centralized and Decentralized MaaS ABM Models
Generates comprehensive comparison analysis and visualizations
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
import json
from datetime import datetime
import os

print("=" * 100)
print("📊 MaaS ABM MODEL COMPARISON ANALYSIS")
print("=" * 100)
print(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print("=" * 100)

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 8)
plt.rcParams['font.size'] = 10

# Create output directory
os.makedirs('comparative_analysis/comparison', exist_ok=True)

def load_data():
    """Load data from both models"""
    print("\n📁 Loading data...")
    
    data = {}
    
    # Try to load centralized data
    try:
        cent_path = 'comparative_analysis/centralized'
        if os.path.exists(f'{cent_path}/trip_data.csv'):
            data['centralized'] = {
                'trips': pd.read_csv(f'{cent_path}/trip_data.csv'),
                'agents': pd.read_csv(f'{cent_path}/agent_data.csv') if os.path.exists(f'{cent_path}/agent_data.csv') else None,
                'system': pd.read_csv(f'{cent_path}/system_data.csv') if os.path.exists(f'{cent_path}/system_data.csv') else None
            }
            print(f"✅ Centralized data loaded: {len(data['centralized']['trips'])} trips")
        else:
            print(f"⚠️  Centralized data not found at {cent_path}")
            data['centralized'] = None
    except Exception as e:
        print(f"❌ Error loading centralized data: {e}")
        data['centralized'] = None
    
    # Try to load decentralized data
    try:
        decent_path = 'comparative_analysis/decentralized'
        if os.path.exists(f'{decent_path}/trip_data.csv'):
            data['decentralized'] = {
                'trips': pd.read_csv(f'{decent_path}/trip_data.csv'),
                'agents': pd.read_csv(f'{decent_path}/agent_data.csv') if os.path.exists(f'{decent_path}/agent_data.csv') else None,
                'system': pd.read_csv(f'{decent_path}/system_data.csv') if os.path.exists(f'{decent_path}/system_data.csv') else None
            }
            print(f"✅ Decentralized data loaded: {len(data['decentralized']['trips'])} trips")
        else:
            print(f"⚠️  Decentralized data not found at {decent_path}")
            data['decentralized'] = None
    except Exception as e:
        print(f"❌ Error loading decentralized data: {e}")
        data['decentralized'] = None
    
    return data

def compare_mode_shares(data):
    """Compare mode choice distributions"""
    print("\n📊 Comparing mode shares...")
    
    if not data['centralized'] or not data['decentralized']:
        print("⚠️  Cannot compare - missing data")
        return None
    
    # Calculate mode shares
    cent_modes = data['centralized']['trips']['mode'].value_counts(normalize=True).sort_index()
    decent_modes = data['decentralized']['trips']['mode'].value_counts(normalize=True).sort_index()
    
    # Align indices
    all_modes = sorted(set(cent_modes.index) | set(decent_modes.index))
    cent_modes = cent_modes.reindex(all_modes, fill_value=0)
    decent_modes = decent_modes.reindex(all_modes, fill_value=0)
    
    # Calculate Total Variation Distance
    tvd = 0.5 * np.sum(np.abs(cent_modes - decent_modes))
    
    # Create comparison DataFrame
    comparison = pd.DataFrame({
        'Centralized': cent_modes,
        'Decentralized': decent_modes,
        'Difference': decent_modes - cent_modes,
        'Abs_Difference': np.abs(decent_modes - cent_modes),
        'Pct_Difference': ((decent_modes - cent_modes) / cent_modes * 100).replace([np.inf, -np.inf], 0)
    })
    
    print(f"\n📈 Mode Share Comparison:")
    print(comparison.to_string())
    print(f"\n📊 Total Variation Distance (TVD): {tvd:.4f}")
    print(f"   {'✅ PASS' if tvd < 0.10 else '⚠️  WARNING'} (Expected < 0.10)")
    
    # Save results
    comparison.to_csv('comparative_analysis/comparison/mode_share_comparison.csv')
    
    # Create visualization
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    
    # Bar chart
    x = np.arange(len(all_modes))
    width = 0.35
    ax1.bar(x - width/2, cent_modes, width, label='Centralized', alpha=0.8)
    ax1.bar(x + width/2, decent_modes, width, label='Decentralized', alpha=0.8)
    ax1.set_xlabel('Mode')
    ax1.set_ylabel('Share')
    ax1.set_title('Mode Share Comparison')
    ax1.set_xticks(x)
    ax1.set_xticklabels(all_modes, rotation=45)
    ax1.legend()
    ax1.grid(axis='y', alpha=0.3)
    
    # Difference chart
    ax2.bar(all_modes, comparison['Difference'], color=['red' if x < 0 else 'green' for x in comparison['Difference']])
    ax2.set_xlabel('Mode')
    ax2.set_ylabel('Difference (Decent - Cent)')
    ax2.set_title('Mode Share Differences')
    ax2.axhline(y=0, color='black', linestyle='-', linewidth=0.5)
    ax2.tick_params(axis='x', rotation=45)
    ax2.grid(axis='y', alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('comparative_analysis/comparison/mode_share_comparison.png', dpi=300, bbox_inches='tight')
    print(f"✅ Visualization saved: mode_share_comparison.png")
    
    return {'tvd': tvd, 'comparison': comparison}

def compare_travel_times(data):
    """Compare travel time distributions"""
    print("\n⏱️  Comparing travel times...")
    
    if not data['centralized'] or not data['decentralized']:
        print("⚠️  Cannot compare - missing data")
        return None
    
    cent_times = data['centralized']['trips']['travel_time']
    decent_times = data['decentralized']['trips']['travel_time']
    
    # Calculate statistics
    stats_comparison = pd.DataFrame({
        'Metric': ['Mean', 'Median', 'Std Dev', 'Min', 'Max'],
        'Centralized': [
            cent_times.mean(),
            cent_times.median(),
            cent_times.std(),
            cent_times.min(),
            cent_times.max()
        ],
        'Decentralized': [
            decent_times.mean(),
            decent_times.median(),
            decent_times.std(),
            decent_times.min(),
            decent_times.max()
        ]
    })
    
    stats_comparison['Difference'] = stats_comparison['Decentralized'] - stats_comparison['Centralized']
    stats_comparison['Pct_Difference'] = (stats_comparison['Difference'] / stats_comparison['Centralized'] * 100)
    
    print(f"\n📈 Travel Time Statistics:")
    print(stats_comparison.to_string(index=False))
    
    # Statistical test
    t_stat, p_value = stats.ttest_ind(cent_times, decent_times)
    print(f"\n📊 T-test: t={t_stat:.4f}, p={p_value:.4f}")
    print(f"   {'✅ No significant difference' if p_value > 0.05 else '⚠️  Significant difference detected'}")
    
    # RMSE
    if len(cent_times) == len(decent_times):
        rmse = np.sqrt(np.mean((cent_times - decent_times)**2))
        print(f"📊 RMSE: {rmse:.2f} minutes")
    
    # Save results
    stats_comparison.to_csv('comparative_analysis/comparison/travel_time_comparison.csv', index=False)
    
    return {'stats': stats_comparison, 't_stat': t_stat, 'p_value': p_value}

# Main execution
if __name__ == "__main__":
    print("\n" + "=" * 100)
    print("🚀 STARTING COMPARISON ANALYSIS")
    print("=" * 100)
    
    # Load data
    data = load_data()
    
    if not data['centralized'] and not data['decentralized']:
        print("\n" + "=" * 100)
        print("⚠️  NO DATA AVAILABLE FOR COMPARISON")
        print("=" * 100)
        print("\nℹ️  Please run both models first and export data to:")
        print("   - comparative_analysis/centralized/trip_data.csv")
        print("   - comparative_analysis/decentralized/trip_data.csv")
        print("\nℹ️  See NEXT_STEPS_EXECUTION_GUIDE.md for instructions")
        print("=" * 100)
    else:
        # Run comparisons
        mode_results = compare_mode_shares(data)
        time_results = compare_travel_times(data)
        
        # Generate summary report
        summary = {
            'timestamp': datetime.now().isoformat(),
            'data_available': {
                'centralized': data['centralized'] is not None,
                'decentralized': data['decentralized'] is not None
            },
            'mode_share_tvd': mode_results['tvd'] if mode_results else None,
            'travel_time_p_value': time_results['p_value'] if time_results else None
        }
        
        with open('comparative_analysis/comparison/summary.json', 'w') as f:
            json.dump(summary, f, indent=2)
        
        print("\n" + "=" * 100)
        print("✅ COMPARISON ANALYSIS COMPLETE")
        print("=" * 100)
        print(f"\n📁 Results saved to: comparative_analysis/comparison/")
        print("=" * 100)

