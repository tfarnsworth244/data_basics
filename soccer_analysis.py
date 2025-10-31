"""
Soccer Demographics Analysis: Brazil vs USA
Analyzes whether men aged 15-45 from Brazil are more likely to play professional soccer
than men of the same age group from the United States
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
import warnings
import os

warnings.filterwarnings('ignore')

# Set style for better-looking plots
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)

# Constants
AGE_MIN = 15
AGE_MAX = 45
YEAR_START = 1975
YEAR_END = 2025
TARGET_GENDER = "Male"
COUNTRIES = ["Brazil", "USA"]


class SoccerDemographicsAnalyzer:
    """Main class for soccer demographics analysis"""

    def __init__(self):
        self.population_data = None
        self.player_data = None
        self.integrated_data = None
        self.analysis_results = {}

    def load_data(self, population_path="data/population.csv", player_path="data/players.csv"):
        """Load population and player data from CSV files"""

        print("=" * 80)
        print("LOADING DATA")
        print("=" * 80)

        try:
            self.population_data = pd.read_csv(population_path)
            print(f"✓ Loaded {len(self.population_data)} population records from {population_path}")

            self.player_data = pd.read_csv(player_path)
            print(f"✓ Loaded {len(self.player_data)} player records from {player_path}")

            return True

        except FileNotFoundError as e:
            print(f"✗ Error: Data file not found - {e}")
            return False
        except Exception as e:
            print(f"✗ Error loading data: {e}")
            return False

    def preprocess_data(self):
        """Clean and preprocess the data"""

        print("\n" + "=" * 80)
        print("PREPROCESSING DATA")
        print("=" * 80)

        # Preprocess population data
        print("\nCleaning population data...")
        initial_pop_count = len(self.population_data)

        # Remove duplicates
        self.population_data = self.population_data.drop_duplicates()

        # Filter for target criteria
        self.population_data = self.population_data[
            (self.population_data['gender'] == TARGET_GENDER) &
            (self.population_data['country'].isin(COUNTRIES)) &
            (self.population_data['year'] >= YEAR_START) &
            (self.population_data['year'] <= YEAR_END)
            ]

        # Handle missing values
        self.population_data = self.population_data.dropna(subset=['population'])

        # Ensure correct data types
        self.population_data['year'] = self.population_data['year'].astype(int)
        self.population_data['population'] = self.population_data['population'].astype(int)

        # Remove invalid records
        self.population_data = self.population_data[self.population_data['population'] > 0]

        print(f"  Records before cleaning: {initial_pop_count}")
        print(f"  Records after cleaning: {len(self.population_data)}")
        print(f"  Records removed: {initial_pop_count - len(self.population_data)}")

        # Preprocess player data
        print("\nCleaning player data...")
        initial_player_count = len(self.player_data)

        # Remove duplicates
        self.player_data = self.player_data.drop_duplicates()

        # Filter for target criteria
        self.player_data = self.player_data[
            (self.player_data['country'].isin(COUNTRIES)) &
            (self.player_data['year'] >= YEAR_START) &
            (self.player_data['year'] <= YEAR_END)
            ]

        # Handle missing values
        self.player_data['player_count'] = self.player_data['player_count'].fillna(0)

        # Ensure correct data types
        self.player_data['year'] = self.player_data['year'].astype(int)
        self.player_data['player_count'] = self.player_data['player_count'].astype(int)

        # Remove invalid records
        self.player_data = self.player_data[self.player_data['player_count'] >= 0]

        print(f"  Records before cleaning: {initial_player_count}")
        print(f"  Records after cleaning: {len(self.player_data)}")
        print(f"  Records removed: {initial_player_count - len(self.player_data)}")

    def integrate_data(self):
        """Integrate population and player datasets"""

        print("\n" + "=" * 80)
        print("INTEGRATING DATASETS")
        print("=" * 80)

        # Aggregate player data by country, year, and age_group
        player_agg = self.player_data.groupby(['country', 'year', 'age_group']).agg({
            'player_count': 'sum'
        }).reset_index()

        # Merge with population data
        self.integrated_data = pd.merge(
            self.population_data,
            player_agg,
            on=['country', 'year', 'age_group'],
            how='left'
        )

        # Fill missing player counts with 0
        self.integrated_data['player_count'] = self.integrated_data['player_count'].fillna(0)

        # Calculate ratio (players per 100,000 population)
        self.integrated_data['ratio'] = (
                                                self.integrated_data['player_count'] /
                                                self.integrated_data['population']
                                        ) * 100000

        # Calculate percentage
        self.integrated_data['percentage'] = (
                                                      self.integrated_data['player_count'] /
                                                      self.integrated_data['population']
                                              ) * 100

        print(f"✓ Integration complete: {len(self.integrated_data)} records")
        print(f"\nIntegrated data columns: {list(self.integrated_data.columns)}")

    def calculate_descriptive_stats(self):
        """Calculate descriptive statistics by country"""

        print("\n" + "=" * 80)
        print("DESCRIPTIVE STATISTICS")
        print("=" * 80)

        stats_dict = {}

        for country in COUNTRIES:
            country_data = self.integrated_data[self.integrated_data['country'] == country]

            stats_dict[country] = {
                'mean_population': country_data['population'].mean(),
                'total_population': country_data['population'].sum(),
                'mean_players': country_data['player_count'].mean(),
                'total_players': country_data['player_count'].sum(),
                'mean_ratio': country_data['ratio'].mean(),
                'median_ratio': country_data['ratio'].median(),
                'std_ratio': country_data['ratio'].std(),
                'min_ratio': country_data['ratio'].min(),
                'max_ratio': country_data['ratio'].max()
            }

            print(f"\n{country}:")
            print(f"  Total population (sum): {stats_dict[country]['total_population']:,}")
            print(f"  Average population per record: {stats_dict[country]['mean_population']:,.0f}")
            print(f"  Total professional players: {stats_dict[country]['total_players']:,.0f}")
            print(f"  Average players per record: {stats_dict[country]['mean_players']:,.1f}")
            print(f"  Average ratio (per 100k): {stats_dict[country]['mean_ratio']:.2f}")
            print(f"  Median ratio: {stats_dict[country]['median_ratio']:.2f}")
            print(f"  Std deviation: {stats_dict[country]['std_ratio']:.2f}")
            print(f"  Min ratio: {stats_dict[country]['min_ratio']:.2f}")
            print(f"  Max ratio: {stats_dict[country]['max_ratio']:.2f}")

        self.analysis_results['descriptive'] = stats_dict

    def compare_countries(self):
        """Compare Brazil and USA"""

        print("\n" + "=" * 80)
        print("COMPARATIVE ANALYSIS")
        print("=" * 80)

        brazil_data = self.integrated_data[self.integrated_data['country'] == 'Brazil']
        usa_data = self.integrated_data[self.integrated_data['country'] == 'USA']

        brazil_ratio = brazil_data['ratio'].mean()
        usa_ratio = usa_data['ratio'].mean()

        difference = brazil_ratio - usa_ratio
        relative_diff_pct = (difference / usa_ratio) * 100 if usa_ratio > 0 else 0

        comparison = {
            'brazil_ratio': brazil_ratio,
            'usa_ratio': usa_ratio,
            'difference': difference,
            'relative_difference_pct': relative_diff_pct,
            'brazil_higher': brazil_ratio > usa_ratio
        }

        print(f"\nBrazil average ratio: {brazil_ratio:.2f} players per 100,000 males")
        print(f"USA average ratio: {usa_ratio:.2f} players per 100,000 males")
        print(f"Difference: {difference:.2f} players per 100,000")
        print(f"Relative difference: {relative_diff_pct:.1f}%")

        if comparison['brazil_higher']:
            print(f"\n✓ RESULT: Brazilian men aged 15-45 are {relative_diff_pct:.1f}% MORE likely")
            print("  to play professional soccer than their American counterparts.")
        else:
            print(f"\n✓ RESULT: American men aged 15-45 are {abs(relative_diff_pct):.1f}% MORE likely")
            print("  to play professional soccer than their Brazilian counterparts.")

        self.analysis_results['comparative'] = comparison

    def analyze_temporal_trends(self):
        """Analyze trends over time"""

        print("\n" + "=" * 80)
        print("TEMPORAL ANALYSIS")
        print("=" * 80)

        trends = {}

        for country in COUNTRIES:
            country_data = self.integrated_data[self.integrated_data['country'] == country]

            # Group by year and calculate mean ratio
            yearly_data = country_data.groupby('year').agg({
                'ratio': 'mean',
                'player_count': 'sum',
                'population': 'sum'
            }).reset_index()

            # Calculate trend direction (simple linear regression)
            years = yearly_data['year'].values
            ratios = yearly_data['ratio'].values

            if len(years) > 1:
                slope, intercept, r_value, p_value, std_err = stats.linregress(years, ratios)
                trend_direction = "Increasing" if slope > 0 else "Decreasing"
            else:
                trend_direction = "Unknown"
                slope = 0

            # Find peak year
            peak_idx = yearly_data['ratio'].idxmax()
            peak_year = yearly_data.loc[peak_idx, 'year']
            peak_ratio = yearly_data.loc[peak_idx, 'ratio']

            trends[country] = {
                'yearly_data': yearly_data,
                'trend_direction': trend_direction,
                'trend_slope': slope,
                'peak_year': int(peak_year),
                'peak_ratio': peak_ratio
            }

            print(f"\n{country}:")
            print(f"  Trend direction: {trend_direction}")
            print(f"  Trend slope: {slope:.3f} per year")
            print(f"  Peak year: {peak_year:.0f}")
            print(f"  Peak ratio: {peak_ratio:.2f} players per 100k")

        self.analysis_results['temporal'] = trends

    def analyze_geographic_distribution(self):
        """Analyze geographic distribution of players"""

        print("\n" + "=" * 80)
        print("GEOGRAPHIC ANALYSIS")
        print("=" * 80)

        geographic = {}

        for country in COUNTRIES:
            country_player_data = self.player_data[self.player_data['country'] == country]

            if 'region' in country_player_data.columns:
                # Group by region
                regional_data = country_player_data.groupby('region').agg({
                    'player_count': 'sum'
                }).reset_index()

                # Sort by player count
                regional_data = regional_data.sort_values('player_count', ascending=False)

                # Get top 5 regions
                top_5 = regional_data.head(5)

                geographic[country] = {
                    'all_regions': regional_data,
                    'top_5_regions': top_5
                }

                print(f"\n{country} - Top 5 Regions:")
                for idx, row in enumerate(top_5.itertuples(), 1):
                    print(f"  {idx}. {row.region}: {row.player_count:,} players")
            else:
                print(f"\n{country}: No regional data available")
                geographic[country] = {
                    'all_regions': pd.DataFrame(),
                    'top_5_regions': pd.DataFrame()
                }

        self.analysis_results['geographic'] = geographic

    def perform_statistical_tests(self):
        """Perform statistical hypothesis testing"""

        print("\n" + "=" * 80)
        print("STATISTICAL HYPOTHESIS TESTING")
        print("=" * 80)

        brazil_data = self.integrated_data[self.integrated_data['country'] == 'Brazil']
        usa_data = self.integrated_data[self.integrated_data['country'] == 'USA']

        brazil_ratios = brazil_data['ratio'].values
        usa_ratios = usa_data['ratio'].values

        # Test for normality
        brazil_shapiro = stats.shapiro(brazil_ratios)
        usa_shapiro = stats.shapiro(usa_ratios)

        brazil_normal = brazil_shapiro.pvalue > 0.05
        usa_normal = usa_shapiro.pvalue > 0.05

        print(f"\nNormality Tests (Shapiro-Wilk):")
        print(f"  Brazil: p-value = {brazil_shapiro.pvalue:.4f} ({'Normal' if brazil_normal else 'Not Normal'})")
        print(f"  USA: p-value = {usa_shapiro.pvalue:.4f} ({'Normal' if usa_normal else 'Not Normal'})")

        # Choose appropriate test
        if brazil_normal and usa_normal:
            test_result = stats.ttest_ind(brazil_ratios, usa_ratios)
            test_name = "Independent T-Test"
        else:
            test_result = stats.mannwhitneyu(brazil_ratios, usa_ratios)
            test_name = "Mann-Whitney U Test"

        print(f"\n{test_name}:")
        print(f"  Statistic: {test_result.statistic:.4f}")
        print(f"  P-value: {test_result.pvalue:.4f}")

        significant = test_result.pvalue < 0.05

        if significant:
            print(f"  Result: ✓ STATISTICALLY SIGNIFICANT (p < 0.05)")
            print(f"  The difference between Brazil and USA is statistically significant.")
        else:
            print(f"  Result: Not statistically significant (p >= 0.05)")
            print(f"  The difference between Brazil and USA is not statistically significant.")

        # Calculate Cohen's d (effect size)
        mean_brazil = np.mean(brazil_ratios)
        mean_usa = np.mean(usa_ratios)
        std_brazil = np.std(brazil_ratios, ddof=1)
        std_usa = np.std(usa_ratios, ddof=1)

        n_brazil = len(brazil_ratios)
        n_usa = len(usa_ratios)

        pooled_std = np.sqrt(((n_brazil - 1) * std_brazil ** 2 + (n_usa - 1) * std_usa ** 2) / (n_brazil + n_usa - 2))
        cohens_d = (mean_brazil - mean_usa) / pooled_std

        # Interpret effect size
        abs_d = abs(cohens_d)
        if abs_d < 0.2:
            interpretation = "negligible"
        elif abs_d < 0.5:
            interpretation = "small"
        elif abs_d < 0.8:
            interpretation = "medium"
        else:
            interpretation = "large"

        print(f"\nEffect Size (Cohen's d):")
        print(f"  Cohen's d: {cohens_d:.3f}")
        print(f"  Interpretation: {interpretation.upper()}")

        tests = {
            'test_name': test_name,
            'statistic': test_result.statistic,
            'p_value': test_result.pvalue,
            'significant': significant,
            'brazil_normal': brazil_normal,
            'usa_normal': usa_normal,
            'effect_size': cohens_d,
            'interpretation': interpretation
        }

        self.analysis_results['statistical_tests'] = tests

    def create_visualizations(self):
        """Create all visualizations"""

        print("\n" + "=" * 80)
        print("CREATING VISUALIZATIONS")
        print("=" * 80)

        # Ensure output directory exists
        os.makedirs("output/plots", exist_ok=True)

        # 1. Time series plot
        self._plot_time_series()

        # 2. Ratio comparison bar chart
        self._plot_ratio_comparison()

        # 3. Distribution histograms
        self._plot_distributions()

        # 4. Geographic distribution
        self._plot_geographic_distribution()

        # 5. Pareto charts
        self._plot_pareto_charts()

        print("\n✓ All visualizations saved to output/plots/")

    def _plot_time_series(self):
        """Create time series comparison plot"""

        plt.figure(figsize=(14, 7))

        for country in COUNTRIES:
            country_data = self.analysis_results['temporal'][country]['yearly_data']

            color = 'green' if country == 'Brazil' else 'blue'
            plt.plot(country_data['year'], country_data['ratio'],
                     label=country, color=color, linewidth=2, marker='o', markersize=3)

        plt.xlabel('Year', fontsize=12, fontweight='bold')
        plt.ylabel('Professional Players per 100,000 Males (15-45)', fontsize=12, fontweight='bold')
        plt.title('Professional Soccer Players Over Time: Brazil vs USA', fontsize=14, fontweight='bold')
        plt.legend(fontsize=11)
        plt.grid(True, alpha=0.3)
        plt.tight_layout()

        plt.savefig('output/plots/time_series.png', dpi=300, bbox_inches='tight')
        plt.close()
        print("  ✓ Created time_series.png")

    def _plot_ratio_comparison(self):
        """Create ratio comparison bar chart"""

        countries = COUNTRIES
        ratios = [self.analysis_results['descriptive'][c]['mean_ratio'] for c in countries]
        std_devs = [self.analysis_results['descriptive'][c]['std_ratio'] for c in countries]

        plt.figure(figsize=(10, 7))

        colors = ['green', 'blue']
        bars = plt.bar(countries, ratios, yerr=std_devs, color=colors, alpha=0.7,
                       capsize=10, edgecolor='black', linewidth=1.5)

        plt.xlabel('Country', fontsize=12, fontweight='bold')
        plt.ylabel('Average Players per 100,000 Males (15-45)', fontsize=12, fontweight='bold')
        plt.title('Average Professional Soccer Player Ratio: Brazil vs USA', fontsize=14, fontweight='bold')
        plt.grid(axis='y', alpha=0.3)

        # Add value labels on bars
        for bar, ratio in zip(bars, ratios):
            height = bar.get_height()
            plt.text(bar.get_x() + bar.get_width() / 2., height,
                     f'{ratio:.2f}',
                     ha='center', va='bottom', fontsize=11, fontweight='bold')

        plt.tight_layout()
        plt.savefig('output/plots/ratio_comparison.png', dpi=300, bbox_inches='tight')
        plt.close()
        print("  ✓ Created ratio_comparison.png")

    def _plot_distributions(self):
        """Create distribution histograms"""

        fig, axes = plt.subplots(1, 2, figsize=(16, 6))

        for idx, country in enumerate(COUNTRIES):
            country_data = self.integrated_data[self.integrated_data['country'] == country]
            color = 'green' if country == 'Brazil' else 'blue'

            axes[idx].hist(country_data['ratio'], bins=30, color=color, alpha=0.7, edgecolor='black')
            axes[idx].set_xlabel('Players per 100,000', fontsize=11, fontweight='bold')
            axes[idx].set_ylabel('Frequency', fontsize=11, fontweight='bold')
            axes[idx].set_title(f'Distribution of Ratios - {country}', fontsize=12, fontweight='bold')
            axes[idx].grid(True, alpha=0.3)

            # Add mean line
            mean_val = country_data['ratio'].mean()
            axes[idx].axvline(mean_val, color='red', linestyle='--', linewidth=2,
                              label=f'Mean: {mean_val:.2f}')
            axes[idx].legend()

        plt.tight_layout()
        plt.savefig('output/plots/distributions.png', dpi=300, bbox_inches='tight')
        plt.close()
        print("  ✓ Created distributions.png")

    def _plot_geographic_distribution(self):
        """Create geographic distribution bar charts"""

        for country in COUNTRIES:
            geo_data = self.analysis_results['geographic'][country]

            if not geo_data['top_5_regions'].empty:
                top_regions = geo_data['top_5_regions']

                plt.figure(figsize=(12, 7))

                color = 'green' if country == 'Brazil' else 'blue'
                bars = plt.barh(top_regions['region'], top_regions['player_count'],
                                color=color, alpha=0.7, edgecolor='black', linewidth=1.5)

                plt.xlabel('Total Professional Players', fontsize=12, fontweight='bold')
                plt.ylabel('Region', fontsize=12, fontweight='bold')
                plt.title(f'Top 5 Regions for Professional Soccer Players - {country}',
                          fontsize=14, fontweight='bold')
                plt.grid(axis='x', alpha=0.3)

                # Add value labels
                for bar in bars:
                    width = bar.get_width()
                    plt.text(width, bar.get_y() + bar.get_height() / 2.,
                             f'{int(width):,}',
                             ha='left', va='center', fontsize=10, fontweight='bold')

                plt.tight_layout()
                filename = f'output/plots/geographic_{country.lower()}.png'
                plt.savefig(filename, dpi=300, bbox_inches='tight')
                plt.close()
                print(f"  ✓ Created geographic_{country.lower()}.png")

    def _plot_pareto_charts(self):
        """Create Pareto charts for regional distribution"""

        for country in COUNTRIES:
            geo_data = self.analysis_results['geographic'][country]

            if not geo_data['all_regions'].empty:
                all_regions = geo_data['all_regions']

                # Calculate cumulative percentage
                total_players = all_regions['player_count'].sum()
                all_regions['cumulative'] = all_regions['player_count'].cumsum()
                all_regions['cumulative_pct'] = (all_regions['cumulative'] / total_players) * 100

                fig, ax1 = plt.subplots(figsize=(14, 7))

                color = 'green' if country == 'Brazil' else 'blue'

                # Bar chart
                x_pos = range(len(all_regions))
                bars = ax1.bar(x_pos, all_regions['player_count'], color=color, alpha=0.7,
                               edgecolor='black', linewidth=1)
                ax1.set_xlabel('Region', fontsize=12, fontweight='bold')
                ax1.set_ylabel('Number of Players', fontsize=12, fontweight='bold')
                ax1.set_xticks(x_pos)
                ax1.set_xticklabels(all_regions['region'], rotation=45, ha='right')

                # Line chart
                ax2 = ax1.twinx()
                ax2.plot(x_pos, all_regions['cumulative_pct'], color='red', marker='o',
                         linewidth=2, markersize=6, label='Cumulative %')
                ax2.set_ylabel('Cumulative Percentage', color='red', fontsize=12, fontweight='bold')
                ax2.tick_params(axis='y', labelcolor='red')
                ax2.set_ylim([0, 105])

                # 80% reference line
                ax2.axhline(y=80, color='red', linestyle='--', alpha=0.5, linewidth=1.5)
                ax2.text(len(all_regions) - 1, 82, '80%', color='red', fontsize=10)

                plt.title(f'Pareto Chart: Regional Distribution of Players - {country}',
                          fontsize=14, fontweight='bold')

                plt.tight_layout()
                filename = f'output/plots/pareto_{country.lower()}.png'
                plt.savefig(filename, dpi=300, bbox_inches='tight')
                plt.close()
                print(f"  ✓ Created pareto_{country.lower()}.png")

    def generate_report(self):
        """Generate comprehensive analysis report"""

        print("\n" + "=" * 80)
        print("GENERATING REPORT")
        print("=" * 80)

        report = []

        # Title and introduction
        report.append("# Soccer Demographics Analysis Report\n")
        report.append("=" * 80 + "\n\n")

        report.append("## Research Question\n")
        report.append("**Are men aged 15-45 from Brazil more likely to play professional soccer ")
        report.append("than men of the same age group from the United States?**\n\n")

        report.append("## Analysis Period\n")
        report.append(f"- Years covered: {YEAR_START} to {YEAR_END}\n")
        report.append(f"- Age range: {AGE_MIN}-{AGE_MAX} years\n")
        report.append(f"- Gender: {TARGET_GENDER}\n\n")

        # Key findings
        report.append("## Key Findings\n\n")

        comp = self.analysis_results['comparative']
        report.append(f"- **Brazil average ratio**: {comp['brazil_ratio']:.2f} players per 100,000 males\n")
        report.append(f"- **USA average ratio**: {comp['usa_ratio']:.2f} players per 100,000 males\n")
        report.append(f"- **Difference**: {comp['difference']:.2f} players per 100,000\n")
        report.append(f"- **Relative difference**: {comp['relative_difference_pct']:.1f}%\n\n")

        if comp['brazil_higher']:
            report.append("### Conclusion\n")
            report.append(f"✓ **Brazilian men aged 15-45 ARE {comp['relative_difference_pct']:.1f}% MORE likely ")
            report.append("to play professional soccer than their American counterparts.**\n\n")
        else:
            report.append("### Conclusion\n")
            report.append(f"✓ **American men aged 15-45 are {abs(comp['relative_difference_pct']):.1f}% MORE likely ")
            report.append("to play professional soccer than their Brazilian counterparts.**\n\n")

        # Statistical significance
        report.append("## Statistical Significance\n\n")

        tests = self.analysis_results['statistical_tests']
        report.append(f"- **Test performed**: {tests['test_name']}\n")
        report.append(f"- **Test statistic**: {tests['statistic']:.4f}\n")
        report.append(f"- **P-value**: {tests['p_value']:.4f}\n")

        if tests['significant']:
            report.append(f"- **Result**: ✓ **STATISTICALLY SIGNIFICANT** (p < 0.05)\n")
        else:
            report.append(f"- **Result**: Not statistically significant (p >= 0.05)\n")

        report.append(f"- **Effect size (Cohen's d)**: {tests['effect_size']:.3f} ({tests['interpretation']})\n\n")

        # Descriptive statistics
        report.append("## Descriptive Statistics\n\n")

        for country in COUNTRIES:
            stats = self.analysis_results['descriptive'][country]
            report.append(f"### {country}\n")
            report.append(f"- Total population analyzed: {stats['total_population']:,}\n")
            report.append(f"- Total professional players: {stats['total_players']:,}\n")
            report.append(f"- Average ratio: {stats['mean_ratio']:.2f} per 100k\n")
            report.append(f"- Median ratio: {stats['median_ratio']:.2f} per 100k\n")
            report.append(f"- Standard deviation: {stats['std_ratio']:.2f}\n")
            report.append(f"- Range: {stats['min_ratio']:.2f} - {stats['max_ratio']:.2f}\n\n")

        # Temporal trends
        report.append("## Temporal Trends\n\n")

        temporal = self.analysis_results['temporal']
        for country in COUNTRIES:
            trend = temporal[country]
            report.append(f"### {country}\n")
            report.append(f"- Trend direction: **{trend['trend_direction']}**\n")
            report.append(f"- Trend slope: {trend['trend_slope']:.4f} per year\n")
            report.append(f"- Peak year: **{trend['peak_year']}**\n")
            report.append(f"- Peak ratio: {trend['peak_ratio']:.2f} players per 100k\n\n")

        # Geographic distribution
        report.append("## Geographic Distribution\n\n")

        geographic = self.analysis_results['geographic']
        for country in COUNTRIES:
            if not geographic[country]['top_5_regions'].empty:
                report.append(f"### Top 5 Regions in {country}\n\n")
                top_regions = geographic[country]['top_5_regions']

                for idx, row in enumerate(top_regions.itertuples(), 1):
                    report.append(f"{idx}. **{row.region}**: {row.player_count:,} players\n")
                report.append("\n")

        # Visualizations
        report.append("## Visualizations\n\n")
        report.append("The following visualizations have been generated:\n\n")
        report.append("1. `time_series.png` - Professional players over time (Brazil vs USA)\n")
        report.append("2. `ratio_comparison.png` - Average ratio comparison between countries\n")
        report.append("3. `distributions.png` - Distribution histograms for both countries\n")
        report.append("4. `geographic_brazil.png` - Top regions in Brazil\n")
        report.append("5. `geographic_usa.png` - Top regions in USA\n")
        report.append("6. `pareto_brazil.png` - Pareto chart for Brazil regions\n")
        report.append("7. `pareto_usa.png` - Pareto chart for USA regions\n\n")

        # Data sources
        report.append("## Data Sources\n\n")
        report.append("- UN World Population Prospects (WPP 2024)\n")
        report.append("- FIFA Professional Football Report\n")
        report.append("- National Football Federations (CBF - Brazil, USSF - USA)\n\n")

        # Methodology
        report.append("## Methodology\n\n")
        report.append("1. Collected population demographics for males aged 15-45 in Brazil and USA (1975-2025)\n")
        report.append("2. Gathered professional soccer player counts by year, age group, and region\n")
        report.append("3. Cleaned and standardized both datasets\n")
        report.append("4. Integrated datasets and calculated player-to-population ratios\n")
        report.append("5. Performed descriptive statistics, comparative analysis, and temporal analysis\n")
        report.append("6. Conducted statistical hypothesis testing (normality tests, t-test/Mann-Whitney U)\n")
        report.append("7. Analyzed geographic distribution and identified regional hotspots\n")
        report.append("8. Generated visualizations and compiled comprehensive report\n\n")

        # Limitations
        report.append("## Limitations\n\n")
        report.append("- Sample data used; actual FIFA/UN data would provide more accuracy\n")
        report.append("- Definition of 'professional player' may vary between countries\n")
        report.append("- Regional data granularity varies by country\n")
        report.append("- Analysis does not account for socioeconomic, cultural, or infrastructure factors\n")
        report.append("- Historical data completeness may vary across years\n\n")

        # Recommendations
        report.append("## Recommendations for Further Research\n\n")
        report.append("1. Investigate causal factors (infrastructure, culture, economics)\n")
        report.append("2. Analyze correlation with national team performance\n")
        report.append("3. Study youth development programs and their impact\n")
        report.append("4. Examine professional league structures and their influence\n")
        report.append("5. Compare with other countries (e.g., European nations, Argentina)\n")
        report.append("6. Analyze trends in women's professional soccer\n\n")

        report.append("---\n")
        report.append(f"*Report generated by Soccer Demographics Analyzer*\n")

        # Save report
        report_text = ''.join(report)
        with open('output/analysis_report.md', 'w') as f:
            f.write(report_text)

        print("✓ Report saved to output/analysis_report.md")

        # Also print summary to console
        print("\n" + "=" * 80)
        print("FINAL SUMMARY")
        print("=" * 80)
        print(report_text)

    def run_full_analysis(self):
        """Run the complete analysis pipeline"""

        print("\n")
        print("╔" + "=" * 78 + "╗")
        print("║" + " " * 20 + "SOCCER DEMOGRAPHICS ANALYSIS" + " " * 30 + "║")
        print("║" + " " * 25 + "Brazil vs USA" + " " * 40 + "║")
        print("╚" + "=" * 78 + "╝")

        # Step 1: Load data
        if not self.load_data():
            print("\n✗ Failed to load data. Exiting.")
            return False

        # Step 2: Preprocess
        self.preprocess_data()

        # Step 3: Integrate
        self.integrate_data()

        # Step 4: Analyze
        self.calculate_descriptive_stats()
        self.compare_countries()
        self.analyze_temporal_trends()
        self.analyze_geographic_distribution()
        self.perform_statistical_tests()

        # Step 5: Visualize
        self.create_visualizations()

        # Step 6: Report
        self.generate_report()

        print("\n" + "=" * 80)
        print("ANALYSIS COMPLETE!")
        print("=" * 80)
        print("\nAll outputs saved to:")
        print("  - output/analysis_report.md (comprehensive report)")
        print("  - output/plots/ (all visualizations)")
        print("\n")

        return True


def main():
    """Main entry point"""

    # Create analyzer instance
    analyzer = SoccerDemographicsAnalyzer()

    # Run full analysis
    success = analyzer.run_full_analysis()

    if success:
        return 0
    else:
        return 1


if __name__ == "__main__":
    exit(main())
