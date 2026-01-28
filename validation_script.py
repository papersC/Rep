"""
Validation Script for MaaS ABM Calibration
Compares outputs from centralized and decentralized models to verify alignment.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
import json

class MaaSCalibrationValidator:
    """Validates calibration between centralized and decentralized models."""
    
    def __init__(self, centralized_output_dir, decentralized_output_dir):
        self.cent_dir = Path(centralized_output_dir)
        self.decent_dir = Path(decentralized_output_dir)
        self.results = {}
        
    def load_data(self):
        """Load output data from both models."""
        print("📂 Loading data from both models...")
        
        # Load trip-level data
        self.cent_trips = pd.read_csv(self.cent_dir / "trip_data.csv")
        self.decent_trips = pd.read_csv(self.decent_dir / "trip_data.csv")
        
        # Load agent-level data
        self.cent_agents = pd.read_csv(self.cent_dir / "agent_data.csv")
        self.decent_agents = pd.read_csv(self.decent_dir / "agent_data.csv")
        
        # Load system-level data
        self.cent_system = pd.read_csv(self.cent_dir / "system_data.csv")
        self.decent_system = pd.read_csv(self.decent_dir / "system_data.csv")
        
        print(f"✅ Loaded {len(self.cent_trips)} centralized trips")
        print(f"✅ Loaded {len(self.decent_trips)} decentralized trips")
        
    def compare_mode_shares(self):
        """Compare mode share distributions."""
        print("\n📊 Comparing Mode Shares...")
        
        cent_modes = self.cent_trips['mode'].value_counts(normalize=True).sort_index()
        decent_modes = self.decent_trips['mode'].value_counts(normalize=True).sort_index()
        
        comparison = pd.DataFrame({
            'Centralized': cent_modes,
            'Decentralized': decent_modes,
            'Difference': (decent_modes - cent_modes).abs()
        })
        
        print(comparison)
        
        # Calculate total variation distance
        tvd = comparison['Difference'].sum() / 2
        self.results['mode_share_tvd'] = tvd
        
        if tvd < 0.05:
            print(f"✅ Mode shares well aligned (TVD: {tvd:.4f})")
        elif tvd < 0.10:
            print(f"⚠️  Mode shares moderately aligned (TVD: {tvd:.4f})")
        else:
            print(f"❌ Mode shares poorly aligned (TVD: {tvd:.4f})")
            
        return comparison
    
    def compare_travel_times(self):
        """Compare travel time distributions."""
        print("\n⏱️  Comparing Travel Times...")
        
        cent_mean = self.cent_trips['total_time'].mean()
        decent_mean = self.decent_trips['total_time'].mean()
        
        cent_std = self.cent_trips['total_time'].std()
        decent_std = self.decent_trips['total_time'].std()
        
        print(f"Centralized: μ={cent_mean:.2f}, σ={cent_std:.2f}")
        print(f"Decentralized: μ={decent_mean:.2f}, σ={decent_std:.2f}")
        
        diff_pct = abs(decent_mean - cent_mean) / cent_mean * 100
        self.results['travel_time_diff_pct'] = diff_pct
        
        if diff_pct < 5:
            print(f"✅ Travel times well aligned ({diff_pct:.2f}% difference)")
        elif diff_pct < 10:
            print(f"⚠️  Travel times moderately aligned ({diff_pct:.2f}% difference)")
        else:
            print(f"❌ Travel times poorly aligned ({diff_pct:.2f}% difference)")
            
    def compare_prices(self):
        """Compare price distributions."""
        print("\n💰 Comparing Prices...")
        
        cent_mean = self.cent_trips['final_price'].mean()
        decent_mean = self.decent_trips['final_price'].mean()
        
        print(f"Centralized: μ={cent_mean:.2f}")
        print(f"Decentralized: μ={decent_mean:.2f}")
        
        diff_pct = abs(decent_mean - cent_mean) / cent_mean * 100
        self.results['price_diff_pct'] = diff_pct
        
        if diff_pct < 5:
            print(f"✅ Prices well aligned ({diff_pct:.2f}% difference)")
        elif diff_pct < 10:
            print(f"⚠️  Prices moderately aligned ({diff_pct:.2f}% difference)")
        else:
            print(f"❌ Prices poorly aligned ({diff_pct:.2f}% difference)")
            
    def compare_income_equity(self):
        """Compare equity metrics across income groups."""
        print("\n⚖️  Comparing Income Equity...")
        
        for income in ['low', 'middle', 'high']:
            cent_income = self.cent_trips[self.cent_trips['income_level'] == income]
            decent_income = self.decent_trips[self.decent_trips['income_level'] == income]
            
            cent_avg_cost = cent_income['final_price'].mean()
            decent_avg_cost = decent_income['final_price'].mean()
            
            print(f"{income.capitalize()}: Cent={cent_avg_cost:.2f}, Decent={decent_avg_cost:.2f}")
            
    def compare_success_rates(self):
        """Compare trip success rates."""
        print("\n✅ Comparing Success Rates...")
        
        cent_success = self.cent_trips['trip_success'].mean()
        decent_success = self.decent_trips['trip_success'].mean()
        
        print(f"Centralized: {cent_success:.2%}")
        print(f"Decentralized: {decent_success:.2%}")
        
        diff = abs(decent_success - cent_success)
        self.results['success_rate_diff'] = diff
        
        if diff < 0.05:
            print(f"✅ Success rates well aligned ({diff:.2%} difference)")
        else:
            print(f"⚠️  Success rates differ by {diff:.2%}")
            
    def generate_plots(self, output_dir="validation_plots"):
        """Generate comparison plots."""
        print(f"\n📈 Generating plots in {output_dir}/...")
        Path(output_dir).mkdir(exist_ok=True)
        
        # Mode share comparison
        fig, ax = plt.subplots(figsize=(10, 6))
        cent_modes = self.cent_trips['mode'].value_counts(normalize=True)
        decent_modes = self.decent_trips['mode'].value_counts(normalize=True)
        
        x = np.arange(len(cent_modes))
        width = 0.35
        
        ax.bar(x - width/2, cent_modes.values, width, label='Centralized', alpha=0.8)
        ax.bar(x + width/2, decent_modes.values, width, label='Decentralized', alpha=0.8)
        
        ax.set_xlabel('Mode')
        ax.set_ylabel('Share')
        ax.set_title('Mode Share Comparison')
        ax.set_xticks(x)
        ax.set_xticklabels(cent_modes.index, rotation=45)
        ax.legend()
        plt.tight_layout()
        plt.savefig(f"{output_dir}/mode_share_comparison.png", dpi=300)
        plt.close()
        
        # Travel time distribution
        fig, ax = plt.subplots(figsize=(10, 6))
        ax.hist(self.cent_trips['total_time'], bins=30, alpha=0.5, label='Centralized', density=True)
        ax.hist(self.decent_trips['total_time'], bins=30, alpha=0.5, label='Decentralized', density=True)
        ax.set_xlabel('Total Travel Time')
        ax.set_ylabel('Density')
        ax.set_title('Travel Time Distribution Comparison')
        ax.legend()
        plt.tight_layout()
        plt.savefig(f"{output_dir}/travel_time_distribution.png", dpi=300)
        plt.close()
        
        print("✅ Plots generated")
        
    def generate_report(self, output_file="validation_report.json"):
        """Generate JSON validation report."""
        print(f"\n📄 Generating validation report: {output_file}")
        
        report = {
            "validation_date": pd.Timestamp.now().isoformat(),
            "data_summary": {
                "centralized_trips": len(self.cent_trips),
                "decentralized_trips": len(self.decent_trips),
                "centralized_agents": len(self.cent_agents),
                "decentralized_agents": len(self.decent_agents)
            },
            "metrics": self.results,
            "status": "PASS" if all([
                self.results.get('mode_share_tvd', 1) < 0.10,
                self.results.get('travel_time_diff_pct', 100) < 10,
                self.results.get('price_diff_pct', 100) < 10
            ]) else "FAIL"
        }
        
        with open(output_file, 'w') as f:
            json.dump(report, f, indent=2)
            
        print(f"✅ Report saved: {report['status']}")
        return report

def main():
    """Run validation."""
    print("=" * 60)
    print("MaaS ABM Calibration Validation")
    print("=" * 60)
    
    validator = MaaSCalibrationValidator(
        centralized_output_dir="centralized_outputs",
        decentralized_output_dir="decentralized_outputs"
    )
    
    validator.load_data()
    validator.compare_mode_shares()
    validator.compare_travel_times()
    validator.compare_prices()
    validator.compare_income_equity()
    validator.compare_success_rates()
    validator.generate_plots()
    report = validator.generate_report()
    
    print("\n" + "=" * 60)
    print(f"VALIDATION {report['status']}")
    print("=" * 60)

if __name__ == "__main__":
    main()

