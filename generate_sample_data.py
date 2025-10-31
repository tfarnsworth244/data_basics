"""
Generate sample data for soccer demographics analysis
This script creates realistic sample datasets for population and professional players
"""

import pandas as pd
import numpy as np

# Set random seed for reproducibility
np.random.seed(42)

def generate_population_data():
    """Generate sample population data for Brazil and USA (1975-2025)"""

    years = range(1975, 2026)
    countries = ["Brazil", "USA"]
    age_groups = ["15-20", "21-25", "26-30", "31-35", "36-40", "41-45"]

    data = []

    for country in countries:
        for year in years:
            for age_group in age_groups:
                # Base population (varies by country and grows over time)
                if country == "Brazil":
                    base_pop = 5_000_000 + (year - 1975) * 50_000
                    growth_factor = 1.02  # Brazil has higher growth
                else:  # USA
                    base_pop = 7_000_000 + (year - 1975) * 30_000
                    growth_factor = 1.01  # USA has moderate growth

                # Add some variation by age group
                age_factor = {
                    "15-20": 1.1,
                    "21-25": 1.0,
                    "26-30": 0.95,
                    "31-35": 0.9,
                    "36-40": 0.85,
                    "41-45": 0.8
                }[age_group]

                population = int(base_pop * age_factor * (growth_factor ** (year - 1975)))

                # Add some random variation
                population = int(population * np.random.uniform(0.95, 1.05))

                data.append({
                    "country": country,
                    "year": year,
                    "age_group": age_group,
                    "gender": "Male",
                    "population": population
                })

    df = pd.DataFrame(data)
    return df


def generate_player_data():
    """Generate sample professional player data for Brazil and USA (1975-2025)"""

    years = range(1975, 2026)
    countries = ["Brazil", "USA"]
    age_groups = ["15-20", "21-25", "26-30", "31-35", "36-40", "41-45"]

    # Regions
    brazil_regions = ["São Paulo", "Rio de Janeiro", "Minas Gerais", "Rio Grande do Sul",
                      "Paraná", "Bahia", "Pernambuco", "Santa Catarina"]
    usa_regions = ["California", "Texas", "Florida", "New York", "Illinois",
                   "Pennsylvania", "New Jersey", "Georgia"]

    data = []

    for country in countries:
        regions = brazil_regions if country == "Brazil" else usa_regions

        for year in years:
            for age_group in age_groups:
                # Brazil has historically higher participation in soccer
                if country == "Brazil":
                    base_players = 800
                    # Soccer grew in Brazil from 1975-2010, then plateaued
                    if year < 2010:
                        time_factor = 1 + (year - 1975) * 0.015
                    else:
                        time_factor = 1 + (2010 - 1975) * 0.015
                else:  # USA
                    base_players = 200
                    # Soccer grew slowly in USA, accelerated after 1990s (MLS era)
                    if year < 1995:
                        time_factor = 1 + (year - 1975) * 0.005
                    else:
                        time_factor = 1 + (1995 - 1975) * 0.005 + (year - 1995) * 0.025

                # Peak age for professional players is 21-30
                age_factor = {
                    "15-20": 0.3,  # Youth/academy players
                    "21-25": 1.0,  # Peak
                    "26-30": 1.2,  # Prime
                    "31-35": 0.7,  # Declining
                    "36-40": 0.3,  # Veterans
                    "41-45": 0.1   # Rare veterans
                }[age_group]

                total_players = int(base_players * time_factor * age_factor)

                # Add random variation
                total_players = int(total_players * np.random.uniform(0.9, 1.1))

                # Distribute players across regions (some regions are stronger)
                region_weights = np.random.dirichlet(np.ones(len(regions)) * 2)

                for region, weight in zip(regions, region_weights):
                    player_count = int(total_players * weight)

                    if player_count > 0:  # Only add if there are players
                        data.append({
                            "country": country,
                            "year": year,
                            "age_group": age_group,
                            "region": region,
                            "player_count": player_count
                        })

    df = pd.DataFrame(data)
    return df


def main():
    """Generate and save sample data"""

    print("Generating sample population data...")
    population_df = generate_population_data()
    population_df.to_csv("data/population.csv", index=False)
    print(f"Created data/population.csv with {len(population_df)} records")
    print(f"Sample:\n{population_df.head(10)}\n")

    print("Generating sample player data...")
    player_df = generate_player_data()
    player_df.to_csv("data/players.csv", index=False)
    print(f"Created data/players.csv with {len(player_df)} records")
    print(f"Sample:\n{player_df.head(10)}\n")

    print("Sample data generation complete!")
    print("\nData summary:")
    print(f"  Population records: {len(population_df)}")
    print(f"  Player records: {len(player_df)}")
    print(f"  Years covered: 1975-2025")
    print(f"  Countries: Brazil, USA")


if __name__ == "__main__":
    main()
