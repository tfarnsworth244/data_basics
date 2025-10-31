#!/usr/bin/env python3
"""
Main script to run the complete soccer demographics analysis
This script will:
1. Generate sample data (if not exists)
2. Run the complete analysis
3. Generate visualizations and report
"""

import os
import sys

def main():
    print("=" * 80)
    print("Soccer Demographics Analysis: Brazil vs USA")
    print("=" * 80)
    print()

    # Check if data exists
    if not os.path.exists("data/population.csv") or not os.path.exists("data/players.csv"):
        print("Data files not found. Generating sample data...")
        print()

        import generate_sample_data
        generate_sample_data.main()
        print()

    # Run the analysis
    print("Starting analysis...")
    print()

    import soccer_analysis
    result = soccer_analysis.main()

    if result == 0:
        print("\n" + "=" * 80)
        print("SUCCESS! Analysis completed successfully.")
        print("=" * 80)
        print("\nCheck the following files for results:")
        print("  📊 output/analysis_report.md - Detailed analysis report")
        print("  📈 output/plots/ - All visualization charts")
        print()
    else:
        print("\n" + "=" * 80)
        print("ERROR: Analysis failed.")
        print("=" * 80)
        sys.exit(1)


if __name__ == "__main__":
    main()
