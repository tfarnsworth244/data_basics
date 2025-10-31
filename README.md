# Soccer Demographics Analysis: Brazil vs USA

A comprehensive data analysis project examining whether men aged 15-45 from Brazil are more likely to play professional soccer than their American counterparts.

## Project Overview

This project analyzes soccer (football) demographics across Brazil and the United States over a 50-year period (1975-2025) to determine which country has a higher likelihood of professional soccer participation among males aged 15-45.

## Research Question

**Are men aged 15-45 from Brazil more likely to play professional soccer than men of the same age group from the United States?**

## Project Structure

```
data_basics/
├── README.md                    # This file
├── QUESTION.md                  # Detailed research question and requirements
├── ALGORITHM.md                 # Step-by-step algorithm documentation
├── PSEUDOCODE.md                # Detailed pseudocode implementation
├── requirements.txt             # Python dependencies
├── generate_sample_data.py      # Script to generate sample datasets
├── soccer_analysis.py           # Main analysis implementation
├── run_analysis.py              # Main execution script
├── data/                        # Data directory
│   ├── population.csv          # Population demographics data
│   └── players.csv             # Professional player data
└── output/                      # Analysis results
    ├── analysis_report.md      # Comprehensive analysis report
    └── plots/                  # Visualization charts
        ├── time_series.png
        ├── ratio_comparison.png
        ├── distributions.png
        ├── geographic_brazil.png
        ├── geographic_usa.png
        ├── pareto_brazil.png
        └── pareto_usa.png
```

## Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Setup

1. Clone the repository:
```bash
git clone <repository-url>
cd data_basics
```

2. Install required packages:
```bash
pip install -r requirements.txt
```

## Usage

### Quick Start

Run the complete analysis with a single command:

```bash
python run_analysis.py
```

This will:
1. Generate sample data (if not already present)
2. Run the complete analysis
3. Generate visualizations
4. Create a comprehensive report

### Step-by-Step Execution

If you prefer to run each step manually:

1. **Generate Sample Data**:
```bash
python generate_sample_data.py
```

2. **Run Analysis**:
```bash
python soccer_analysis.py
```

## Methodology

The analysis follows these steps:

1. **Data Collection**: Gather population and professional player data
2. **Data Preprocessing**: Clean, standardize, and validate data
3. **Data Integration**: Merge datasets and calculate ratios
4. **Statistical Analysis**:
   - Descriptive statistics
   - Comparative analysis
   - Temporal trends
   - Geographic distribution
   - Hypothesis testing
5. **Visualization**: Generate charts and graphs
6. **Reporting**: Compile comprehensive findings

## Key Features

- **Descriptive Statistics**: Mean, median, standard deviation of player ratios
- **Comparative Analysis**: Direct comparison between Brazil and USA
- **Temporal Analysis**: Trends over 50-year period
- **Geographic Analysis**: Regional distribution and hotspots
- **Statistical Testing**: Hypothesis testing with normality checks
- **Effect Size Calculation**: Cohen's d for practical significance
- **Comprehensive Visualizations**: 7+ charts and graphs
- **Detailed Report**: Markdown-formatted analysis report

## Data Fields

### Population Data
- `country`: Brazil or USA
- `year`: 1975-2025
- `age_group`: 15-20, 21-25, 26-30, 31-35, 36-40, 41-45
- `gender`: Male
- `population`: Total population count

### Player Data
- `country`: Brazil or USA
- `year`: 1975-2025
- `age_group`: Age range
- `region`: State/province
- `player_count`: Number of professional players

## Analysis Output

### Visualizations

1. **Time Series Plot**: Player ratios over time for both countries
2. **Ratio Comparison**: Bar chart comparing average ratios
3. **Distribution Histograms**: Statistical distributions for each country
4. **Geographic Maps**: Top 5 regions by player count
5. **Pareto Charts**: 80/20 analysis of regional distribution

### Report Sections

- Research question and methodology
- Key findings and conclusion
- Statistical significance testing
- Descriptive statistics
- Temporal trends
- Geographic distribution
- Data sources and limitations
- Recommendations for further research

## Statistical Methods

- **Normality Testing**: Shapiro-Wilk test
- **Hypothesis Testing**: Independent t-test or Mann-Whitney U test
- **Effect Size**: Cohen's d calculation
- **Trend Analysis**: Linear regression
- **Descriptive Statistics**: Mean, median, standard deviation, range

## Data Sources

This project uses sample data based on:
- UN World Population Prospects (WPP 2024)
- FIFA Professional Football Report
- National Football Federations (CBF, USSF)

**Note**: Current implementation uses generated sample data that reflects realistic demographic patterns. For production use, replace with actual data from these sources.

## Requirements

```
pandas>=2.0.0
numpy>=1.24.0
matplotlib>=3.7.0
seaborn>=0.12.0
scipy>=1.10.0
```

## Limitations

- Sample data used for demonstration purposes
- Definition of "professional player" may vary between countries
- Regional data granularity varies
- Does not account for socioeconomic or cultural factors
- Historical data completeness may vary

## Future Enhancements

- Integration with real FIFA/UN data APIs
- Interactive visualizations (Plotly, Dash)
- Machine learning predictions
- Comparison with additional countries
- Analysis of women's professional soccer
- Socioeconomic factor analysis

## Contributing

Contributions are welcome! Please feel free to submit issues or pull requests.

## License

This project is licensed under the MIT License.

## Contact

For questions or feedback, please open an issue in the repository.

---

**Project completed as part of a data analysis fundamentals course.**
