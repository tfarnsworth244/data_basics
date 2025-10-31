# Pseudocode for Soccer Demographics Analysis

## Main Program Flow

```
PROGRAM SoccerDemographicsAnalysis

    // Import required libraries
    IMPORT pandas AS pd
    IMPORT numpy AS np
    IMPORT matplotlib.pyplot AS plt
    IMPORT seaborn AS sns
    FROM scipy.stats IMPORT ttest_ind, mannwhitneyu, shapiro

    // Define constants
    CONSTANT AGE_MIN = 15
    CONSTANT AGE_MAX = 45
    CONSTANT YEAR_START = 1975
    CONSTANT YEAR_END = 2025
    CONSTANT TARGET_GENDER = "Male"
    CONSTANT COUNTRIES = ["Brazil", "USA"]

    // Main execution
    FUNCTION main():
        PRINT "Starting Soccer Demographics Analysis..."

        // Step 1: Load data
        population_data = load_population_data("data/population.csv")
        player_data = load_player_data("data/players.csv")

        // Step 2: Preprocess data
        population_clean = preprocess_population(population_data)
        players_clean = preprocess_players(player_data)

        // Step 3: Integrate datasets
        integrated_data = integrate_datasets(population_clean, players_clean)

        // Step 4: Perform analysis
        analysis_results = perform_analysis(integrated_data)

        // Step 5: Create visualizations
        create_visualizations(integrated_data, analysis_results)

        // Step 6: Generate report
        generate_report(analysis_results)

        PRINT "Analysis complete!"
        RETURN analysis_results

END PROGRAM
```

## Detailed Function Pseudocode

### 1. Data Loading Functions

```
FUNCTION load_population_data(filepath):
    INPUT: filepath (STRING)
    OUTPUT: DataFrame with population data

    TRY:
        df = READ_CSV(filepath)

        IF df IS EMPTY:
            RAISE Error("Population data file is empty")

        // Verify required columns exist
        required_columns = ["country", "year", "age_group", "gender", "population"]
        FOR each column IN required_columns:
            IF column NOT IN df.columns:
                RAISE Error("Missing required column: " + column)

        PRINT "Loaded " + LENGTH(df) + " population records"
        RETURN df

    CATCH FileNotFoundError:
        PRINT "Error: Population data file not found"
        RETURN NULL

    CATCH Exception AS e:
        PRINT "Error loading population data: " + e
        RETURN NULL

END FUNCTION


FUNCTION load_player_data(filepath):
    INPUT: filepath (STRING)
    OUTPUT: DataFrame with player data

    TRY:
        df = READ_CSV(filepath)

        IF df IS EMPTY:
            RAISE Error("Player data file is empty")

        // Verify required columns exist
        required_columns = ["country", "year", "age_group", "player_count", "region"]
        FOR each column IN required_columns:
            IF column NOT IN df.columns:
                RAISE Error("Missing required column: " + column)

        PRINT "Loaded " + LENGTH(df) + " player records"
        RETURN df

    CATCH FileNotFoundError:
        PRINT "Error: Player data file not found"
        RETURN NULL

    CATCH Exception AS e:
        PRINT "Error loading player data: " + e
        RETURN NULL

END FUNCTION
```

### 2. Data Preprocessing Functions

```
FUNCTION preprocess_population(df):
    INPUT: df (DataFrame) - raw population data
    OUTPUT: DataFrame - cleaned population data

    PRINT "Preprocessing population data..."

    // Step 1: Remove duplicates
    df = REMOVE_DUPLICATES(df)

    // Step 2: Standardize gender field
    df["gender"] = df["gender"].MAP(standardize_gender)

    // Step 3: Filter for target gender
    df = FILTER(df WHERE df["gender"] == TARGET_GENDER)

    // Step 4: Filter for target countries
    df = FILTER(df WHERE df["country"] IN COUNTRIES)

    // Step 5: Filter for target age range
    df = FILTER(df WHERE df["age_group"] MATCHES AGE_MIN TO AGE_MAX)

    // Step 6: Filter for target year range
    df = FILTER(df WHERE df["year"] >= YEAR_START AND df["year"] <= YEAR_END)

    // Step 7: Handle missing values
    df = HANDLE_MISSING_VALUES(df)

    // Step 8: Validate data types
    df["year"] = CONVERT_TO_INTEGER(df["year"])
    df["population"] = CONVERT_TO_INTEGER(df["population"])

    // Step 9: Remove invalid records
    df = FILTER(df WHERE df["population"] > 0)

    PRINT "Population data cleaned: " + LENGTH(df) + " records"
    RETURN df

END FUNCTION


FUNCTION standardize_gender(value):
    INPUT: value (STRING) - raw gender value
    OUTPUT: STRING - standardized gender value

    // Convert to lowercase for comparison
    value_lower = LOWERCASE(value)

    IF value_lower IN ["male", "m", "man", "men"]:
        RETURN "Male"
    ELSE IF value_lower IN ["female", "f", "woman", "women"]:
        RETURN "Female"
    ELSE:
        RETURN value  // Return original if unknown

END FUNCTION


FUNCTION preprocess_players(df):
    INPUT: df (DataFrame) - raw player data
    OUTPUT: DataFrame - cleaned player data

    PRINT "Preprocessing player data..."

    // Step 1: Remove duplicates
    df = REMOVE_DUPLICATES(df)

    // Step 2: Filter for target countries
    df = FILTER(df WHERE df["country"] IN COUNTRIES)

    // Step 3: Filter for target age range
    df = FILTER(df WHERE df["age_group"] MATCHES AGE_MIN TO AGE_MAX)

    // Step 4: Filter for target year range
    df = FILTER(df WHERE df["year"] >= YEAR_START AND df["year"] <= YEAR_END)

    // Step 5: Handle missing values
    df = HANDLE_MISSING_VALUES(df)

    // Step 6: Validate data types
    df["year"] = CONVERT_TO_INTEGER(df["year"])
    df["player_count"] = CONVERT_TO_INTEGER(df["player_count"])

    // Step 7: Remove invalid records
    df = FILTER(df WHERE df["player_count"] >= 0)

    // Step 8: Standardize region names
    df["region"] = df["region"].MAP(TITLE_CASE)

    PRINT "Player data cleaned: " + LENGTH(df) + " records"
    RETURN df

END FUNCTION


FUNCTION HANDLE_MISSING_VALUES(df):
    INPUT: df (DataFrame)
    OUTPUT: DataFrame with missing values handled

    FOR each column IN df.columns:
        missing_count = COUNT_MISSING(df[column])
        total_count = LENGTH(df)
        missing_percentage = (missing_count / total_count) * 100

        IF missing_percentage > 0:
            PRINT "Column " + column + " has " + missing_percentage + "% missing values"

        IF missing_percentage > 50:
            // Too many missing values, drop the column
            PRINT "Dropping column " + column + " (too many missing values)"
            df = DROP_COLUMN(df, column)
        ELSE IF missing_percentage > 0 AND missing_percentage <= 50:
            IF column IS NUMERIC:
                // Fill with median
                median_value = MEDIAN(df[column])
                df[column] = FILL_MISSING(df[column], median_value)
            ELSE:
                // Fill with mode or 'Unknown'
                mode_value = MODE(df[column])
                IF mode_value EXISTS:
                    df[column] = FILL_MISSING(df[column], mode_value)
                ELSE:
                    df[column] = FILL_MISSING(df[column], "Unknown")

    RETURN df

END FUNCTION
```

### 3. Data Integration Function

```
FUNCTION integrate_datasets(population_df, players_df):
    INPUT: population_df (DataFrame), players_df (DataFrame)
    OUTPUT: DataFrame - integrated dataset with calculated ratios

    PRINT "Integrating datasets..."

    // Step 1: Merge datasets
    // Join on country, year, and age_group
    integrated = MERGE(
        population_df,
        players_df,
        ON = ["country", "year", "age_group"],
        HOW = "outer"
    )

    // Step 2: Fill missing player counts with 0
    integrated["player_count"] = FILL_MISSING(integrated["player_count"], 0)

    // Step 3: Calculate ratio (players per 100,000 population)
    integrated["ratio"] = CALCULATE_RATIO(integrated)

    // Step 4: Calculate percentage
    integrated["percentage"] = CALCULATE_PERCENTAGE(integrated)

    // Step 5: Sort by country and year
    integrated = SORT(integrated, BY = ["country", "year"])

    PRINT "Integration complete: " + LENGTH(integrated) + " records"
    RETURN integrated

END FUNCTION


FUNCTION CALCULATE_RATIO(df):
    INPUT: df (DataFrame)
    OUTPUT: SERIES - ratio values

    ratio_series = EMPTY_SERIES()

    FOR each row IN df:
        IF row["population"] > 0:
            ratio = (row["player_count"] / row["population"]) * 100000
            APPEND(ratio_series, ratio)
        ELSE:
            APPEND(ratio_series, 0)

    RETURN ratio_series

END FUNCTION


FUNCTION CALCULATE_PERCENTAGE(df):
    INPUT: df (DataFrame)
    OUTPUT: SERIES - percentage values

    percentage_series = EMPTY_SERIES()

    FOR each row IN df:
        IF row["population"] > 0:
            percentage = (row["player_count"] / row["population"]) * 100
            APPEND(percentage_series, percentage)
        ELSE:
            APPEND(percentage_series, 0)

    RETURN percentage_series

END FUNCTION
```

### 4. Analysis Functions

```
FUNCTION perform_analysis(df):
    INPUT: df (DataFrame) - integrated dataset
    OUTPUT: DICTIONARY - analysis results

    PRINT "Performing statistical analysis..."

    results = EMPTY_DICTIONARY()

    // Step 1: Calculate descriptive statistics by country
    results["descriptive"] = calculate_descriptive_stats(df)

    // Step 2: Perform comparative analysis
    results["comparative"] = compare_countries(df)

    // Step 3: Analyze temporal trends
    results["temporal"] = analyze_temporal_trends(df)

    // Step 4: Analyze geographic distribution
    results["geographic"] = analyze_geographic_distribution(df)

    // Step 5: Perform statistical tests
    results["statistical_tests"] = perform_statistical_tests(df)

    RETURN results

END FUNCTION


FUNCTION calculate_descriptive_stats(df):
    INPUT: df (DataFrame)
    OUTPUT: DICTIONARY - descriptive statistics

    stats = EMPTY_DICTIONARY()

    FOR each country IN COUNTRIES:
        country_data = FILTER(df WHERE df["country"] == country)

        stats[country] = {
            "mean_population": MEAN(country_data["population"]),
            "mean_players": MEAN(country_data["player_count"]),
            "mean_ratio": MEAN(country_data["ratio"]),
            "median_ratio": MEDIAN(country_data["ratio"]),
            "std_ratio": STANDARD_DEVIATION(country_data["ratio"]),
            "min_ratio": MIN(country_data["ratio"]),
            "max_ratio": MAX(country_data["ratio"]),
            "total_players": SUM(country_data["player_count"]),
            "total_population": SUM(country_data["population"])
        }

    RETURN stats

END FUNCTION


FUNCTION compare_countries(df):
    INPUT: df (DataFrame)
    OUTPUT: DICTIONARY - comparison results

    brazil_data = FILTER(df WHERE df["country"] == "Brazil")
    usa_data = FILTER(df WHERE df["country"] == "USA")

    brazil_ratio = MEAN(brazil_data["ratio"])
    usa_ratio = MEAN(usa_data["ratio"])

    comparison = {
        "brazil_ratio": brazil_ratio,
        "usa_ratio": usa_ratio,
        "difference": brazil_ratio - usa_ratio,
        "relative_difference_pct": ((brazil_ratio - usa_ratio) / usa_ratio) * 100,
        "brazil_higher": brazil_ratio > usa_ratio
    }

    RETURN comparison

END FUNCTION


FUNCTION analyze_temporal_trends(df):
    INPUT: df (DataFrame)
    OUTPUT: DICTIONARY - temporal analysis results

    trends = EMPTY_DICTIONARY()

    FOR each country IN COUNTRIES:
        country_data = FILTER(df WHERE df["country"] == country)

        // Group by year and calculate average ratio
        yearly_data = GROUP_BY(country_data, "year")
        yearly_ratios = AGGREGATE(yearly_data, "ratio", MEAN)

        // Calculate trend (increasing/decreasing)
        trend_direction = CALCULATE_TREND(yearly_ratios)

        // Identify peak year
        peak_year = FIND_PEAK_YEAR(yearly_ratios)

        trends[country] = {
            "yearly_ratios": yearly_ratios,
            "trend_direction": trend_direction,
            "peak_year": peak_year,
            "peak_ratio": yearly_ratios[peak_year]
        }

    RETURN trends

END FUNCTION


FUNCTION analyze_geographic_distribution(df):
    INPUT: df (DataFrame)
    OUTPUT: DICTIONARY - geographic analysis results

    geographic = EMPTY_DICTIONARY()

    FOR each country IN COUNTRIES:
        country_data = FILTER(df WHERE df["country"] == country AND df["region"] IS NOT NULL)

        // Group by region and calculate metrics
        regional_data = GROUP_BY(country_data, "region")

        regional_stats = EMPTY_LIST()
        FOR each region IN regional_data:
            region_stats = {
                "region": region,
                "total_players": SUM(regional_data[region]["player_count"]),
                "avg_ratio": MEAN(regional_data[region]["ratio"]),
                "population": SUM(regional_data[region]["population"])
            }
            APPEND(regional_stats, region_stats)

        // Sort by total players (descending)
        regional_stats = SORT(regional_stats, BY = "total_players", DESCENDING = TRUE)

        // Get top 5 regions
        top_5_regions = regional_stats[0:5]

        geographic[country] = {
            "all_regions": regional_stats,
            "top_5_regions": top_5_regions
        }

    RETURN geographic

END FUNCTION


FUNCTION perform_statistical_tests(df):
    INPUT: df (DataFrame)
    OUTPUT: DICTIONARY - statistical test results

    brazil_data = FILTER(df WHERE df["country"] == "Brazil")
    usa_data = FILTER(df WHERE df["country"] == "USA")

    brazil_ratios = brazil_data["ratio"].VALUES
    usa_ratios = usa_data["ratio"].VALUES

    // Test for normality
    brazil_normality = SHAPIRO_WILK_TEST(brazil_ratios)
    usa_normality = SHAPIRO_WILK_TEST(usa_ratios)

    both_normal = (brazil_normality.p_value > 0.05) AND (usa_normality.p_value > 0.05)

    // Choose appropriate test
    IF both_normal:
        test_result = T_TEST(brazil_ratios, usa_ratios)
        test_name = "Independent T-Test"
    ELSE:
        test_result = MANN_WHITNEY_U_TEST(brazil_ratios, usa_ratios)
        test_name = "Mann-Whitney U Test"

    // Calculate effect size (Cohen's d)
    effect_size = CALCULATE_COHENS_D(brazil_ratios, usa_ratios)

    tests = {
        "test_name": test_name,
        "statistic": test_result.statistic,
        "p_value": test_result.p_value,
        "significant": test_result.p_value < 0.05,
        "brazil_normal": brazil_normality.p_value > 0.05,
        "usa_normal": usa_normality.p_value > 0.05,
        "effect_size": effect_size,
        "interpretation": INTERPRET_EFFECT_SIZE(effect_size)
    }

    RETURN tests

END FUNCTION


FUNCTION CALCULATE_COHENS_D(group1, group2):
    INPUT: group1 (ARRAY), group2 (ARRAY)
    OUTPUT: FLOAT - Cohen's d effect size

    mean1 = MEAN(group1)
    mean2 = MEAN(group2)

    std1 = STANDARD_DEVIATION(group1)
    std2 = STANDARD_DEVIATION(group2)

    n1 = LENGTH(group1)
    n2 = LENGTH(group2)

    // Pooled standard deviation
    pooled_std = SQRT(((n1 - 1) * std1^2 + (n2 - 1) * std2^2) / (n1 + n2 - 2))

    cohens_d = (mean1 - mean2) / pooled_std

    RETURN cohens_d

END FUNCTION


FUNCTION INTERPRET_EFFECT_SIZE(d):
    INPUT: d (FLOAT) - Cohen's d value
    OUTPUT: STRING - interpretation

    abs_d = ABSOLUTE_VALUE(d)

    IF abs_d < 0.2:
        RETURN "negligible"
    ELSE IF abs_d < 0.5:
        RETURN "small"
    ELSE IF abs_d < 0.8:
        RETURN "medium"
    ELSE:
        RETURN "large"

END FUNCTION
```

### 5. Visualization Functions

```
FUNCTION create_visualizations(df, analysis_results):
    INPUT: df (DataFrame), analysis_results (DICTIONARY)
    OUTPUT: None (saves plots to files)

    PRINT "Creating visualizations..."

    // Create output directory for plots
    CREATE_DIRECTORY("output/plots")

    // Visualization 1: Time series comparison
    plot_time_series(df)

    // Visualization 2: Average ratio comparison
    plot_ratio_comparison(analysis_results["descriptive"])

    // Visualization 3: Distribution histograms
    plot_distributions(df)

    // Visualization 4: Geographic analysis
    plot_geographic_distribution(analysis_results["geographic"])

    // Visualization 5: Pareto chart
    plot_pareto_chart(analysis_results["geographic"])

    PRINT "All visualizations saved to output/plots/"

END FUNCTION


FUNCTION plot_time_series(df):
    INPUT: df (DataFrame)
    OUTPUT: None (saves plot)

    // Group by country and year, calculate mean ratio
    brazil_yearly = FILTER(df WHERE df["country"] == "Brazil")
    brazil_yearly = GROUP_BY(brazil_yearly, "year", AGGREGATE("ratio", MEAN))

    usa_yearly = FILTER(df WHERE df["country"] == "USA")
    usa_yearly = GROUP_BY(usa_yearly, "year", AGGREGATE("ratio", MEAN))

    // Create plot
    CREATE_FIGURE(size = (12, 6))

    PLOT_LINE(
        x = brazil_yearly["year"],
        y = brazil_yearly["ratio"],
        label = "Brazil",
        color = "green",
        linewidth = 2
    )

    PLOT_LINE(
        x = usa_yearly["year"],
        y = usa_yearly["ratio"],
        label = "USA",
        color = "blue",
        linewidth = 2
    )

    SET_XLABEL("Year")
    SET_YLABEL("Professional Players per 100,000 Males (15-45)")
    SET_TITLE("Professional Soccer Players Over Time: Brazil vs USA")
    ADD_LEGEND()
    ADD_GRID()

    SAVE_FIGURE("output/plots/time_series.png")
    CLOSE_FIGURE()

END FUNCTION


FUNCTION plot_ratio_comparison(descriptive_stats):
    INPUT: descriptive_stats (DICTIONARY)
    OUTPUT: None (saves plot)

    countries = LIST(descriptive_stats.keys())
    ratios = [descriptive_stats[country]["mean_ratio"] FOR country IN countries]
    std_devs = [descriptive_stats[country]["std_ratio"] FOR country IN countries]

    // Create plot
    CREATE_FIGURE(size = (10, 6))

    PLOT_BAR(
        x = countries,
        height = ratios,
        yerr = std_devs,
        color = ["green", "blue"],
        alpha = 0.7
    )

    SET_XLABEL("Country")
    SET_YLABEL("Average Players per 100,000 Males (15-45)")
    SET_TITLE("Average Professional Soccer Player Ratio: Brazil vs USA")
    ADD_GRID(axis = "y")

    // Add value labels on bars
    FOR i, ratio IN ENUMERATE(ratios):
        ADD_TEXT(x = i, y = ratio, text = ROUND(ratio, 2))

    SAVE_FIGURE("output/plots/ratio_comparison.png")
    CLOSE_FIGURE()

END FUNCTION


FUNCTION plot_distributions(df):
    INPUT: df (DataFrame)
    OUTPUT: None (saves plot)

    brazil_ratios = FILTER(df WHERE df["country"] == "Brazil")["ratio"]
    usa_ratios = FILTER(df WHERE df["country"] == "USA")["ratio"]

    // Create subplots
    CREATE_FIGURE(size = (14, 6))
    CREATE_SUBPLOTS(1, 2)

    // Brazil histogram
    SELECT_SUBPLOT(1)
    PLOT_HISTOGRAM(brazil_ratios, bins = 30, color = "green", alpha = 0.7)
    SET_XLABEL("Players per 100,000")
    SET_YLABEL("Frequency")
    SET_TITLE("Distribution of Ratios - Brazil")
    ADD_GRID()

    // USA histogram
    SELECT_SUBPLOT(2)
    PLOT_HISTOGRAM(usa_ratios, bins = 30, color = "blue", alpha = 0.7)
    SET_XLABEL("Players per 100,000")
    SET_YLABEL("Frequency")
    SET_TITLE("Distribution of Ratios - USA")
    ADD_GRID()

    SAVE_FIGURE("output/plots/distributions.png")
    CLOSE_FIGURE()

END FUNCTION


FUNCTION plot_geographic_distribution(geographic_data):
    INPUT: geographic_data (DICTIONARY)
    OUTPUT: None (saves plots)

    FOR each country IN COUNTRIES:
        top_regions = geographic_data[country]["top_5_regions"]

        regions = [region["region"] FOR region IN top_regions]
        player_counts = [region["total_players"] FOR region IN top_regions]

        // Create plot
        CREATE_FIGURE(size = (12, 6))

        PLOT_HORIZONTAL_BAR(
            y = regions,
            width = player_counts,
            color = "green" IF country == "Brazil" ELSE "blue",
            alpha = 0.7
        )

        SET_XLABEL("Total Professional Players")
        SET_YLABEL("Region")
        SET_TITLE("Top 5 Regions for Professional Soccer Players - " + country)
        ADD_GRID(axis = "x")

        filename = "output/plots/geographic_" + LOWERCASE(country) + ".png"
        SAVE_FIGURE(filename)
        CLOSE_FIGURE()

END FUNCTION


FUNCTION plot_pareto_chart(geographic_data):
    INPUT: geographic_data (DICTIONARY)
    OUTPUT: None (saves plots)

    FOR each country IN COUNTRIES:
        all_regions = geographic_data[country]["all_regions"]

        regions = [region["region"] FOR region IN all_regions]
        player_counts = [region["total_players"] FOR region IN all_regions]

        // Calculate cumulative percentage
        total_players = SUM(player_counts)
        cumulative_pct = EMPTY_LIST()
        cumsum = 0
        FOR count IN player_counts:
            cumsum = cumsum + count
            pct = (cumsum / total_players) * 100
            APPEND(cumulative_pct, pct)

        // Create plot with two y-axes
        CREATE_FIGURE(size = (14, 6))
        ax1 = CREATE_AXIS()
        ax2 = CREATE_TWIN_AXIS(ax1)

        // Bar chart on primary axis
        ax1.PLOT_BAR(
            x = RANGE(LENGTH(regions)),
            height = player_counts,
            color = "green" IF country == "Brazil" ELSE "blue",
            alpha = 0.7
        )

        // Line chart on secondary axis
        ax2.PLOT_LINE(
            x = RANGE(LENGTH(regions)),
            y = cumulative_pct,
            color = "red",
            marker = "o",
            linewidth = 2
        )

        ax1.SET_XLABEL("Region")
        ax1.SET_YLABEL("Number of Players")
        ax2.SET_YLABEL("Cumulative Percentage", color = "red")
        SET_TITLE("Pareto Chart: Regional Distribution of Players - " + country)

        ax1.SET_XTICKS(RANGE(LENGTH(regions)))
        ax1.SET_XTICKLABELS(regions, rotation = 45, ha = "right")

        // Add 80% reference line
        ax2.PLOT_HORIZONTAL_LINE(y = 80, color = "red", linestyle = "--", alpha = 0.5)

        filename = "output/plots/pareto_" + LOWERCASE(country) + ".png"
        SAVE_FIGURE(filename, bbox_inches = "tight")
        CLOSE_FIGURE()

END FUNCTION
```

### 6. Report Generation Function

```
FUNCTION generate_report(analysis_results):
    INPUT: analysis_results (DICTIONARY)
    OUTPUT: None (saves report to file)

    PRINT "Generating analysis report..."

    report = EMPTY_STRING()

    // Title and introduction
    report += "# Soccer Demographics Analysis Report\n\n"
    report += "## Research Question\n"
    report += "Are men aged 15-45 from Brazil more likely to play professional soccer "
    report += "than men of the same age group from the United States?\n\n"

    // Key findings
    report += "## Key Findings\n\n"

    comp = analysis_results["comparative"]
    report += FORMAT("- Brazil average ratio: %.2f players per 100,000 males\n", comp["brazil_ratio"])
    report += FORMAT("- USA average ratio: %.2f players per 100,000 males\n", comp["usa_ratio"])
    report += FORMAT("- Difference: %.2f players per 100,000\n", comp["difference"])
    report += FORMAT("- Relative difference: %.1f%%\n\n", comp["relative_difference_pct"])

    IF comp["brazil_higher"]:
        report += "**Conclusion**: Brazilian men aged 15-45 ARE more likely to play "
        report += "professional soccer than their American counterparts.\n\n"
    ELSE:
        report += "**Conclusion**: American men aged 15-45 are MORE likely to play "
        report += "professional soccer than their Brazilian counterparts.\n\n"

    // Statistical significance
    report += "## Statistical Significance\n\n"

    tests = analysis_results["statistical_tests"]
    report += FORMAT("Test performed: %s\n", tests["test_name"])
    report += FORMAT("P-value: %.4f\n", tests["p_value"])

    IF tests["significant"]:
        report += "Result: **Statistically significant** (p < 0.05)\n"
    ELSE:
        report += "Result: Not statistically significant (p >= 0.05)\n"

    report += FORMAT("Effect size (Cohen's d): %.3f (%s)\n\n", tests["effect_size"], tests["interpretation"])

    // Temporal trends
    report += "## Temporal Trends\n\n"

    temporal = analysis_results["temporal"]
    FOR each country IN COUNTRIES:
        trend = temporal[country]
        report += FORMAT("### %s\n", country)
        report += FORMAT("- Trend direction: %s\n", trend["trend_direction"])
        report += FORMAT("- Peak year: %d\n", trend["peak_year"])
        report += FORMAT("- Peak ratio: %.2f players per 100,000\n\n", trend["peak_ratio"])

    // Geographic distribution
    report += "## Geographic Distribution\n\n"

    geographic = analysis_results["geographic"]
    FOR each country IN COUNTRIES:
        report += FORMAT("### Top 5 Regions in %s\n\n", country)
        top_regions = geographic[country]["top_5_regions"]

        FOR i, region IN ENUMERATE(top_regions):
            report += FORMAT("%d. %s: %d players (%.2f per 100k)\n",
                           i + 1,
                           region["region"],
                           region["total_players"],
                           region["avg_ratio"])
        report += "\n"

    // Data sources and methodology
    report += "## Data Sources\n\n"
    report += "- UN World Population Prospects (WPP 2024)\n"
    report += "- FIFA Professional Football Report\n"
    report += "- National Football Federations (CBF, USSF)\n\n"

    report += "## Methodology\n\n"
    report += "1. Collected population and professional player data for Brazil and USA\n"
    report += "2. Filtered for males aged 15-45 years\n"
    report += "3. Calculated ratio of professional players per 100,000 population\n"
    report += "4. Performed statistical analysis and hypothesis testing\n"
    report += "5. Generated visualizations and geographic breakdowns\n\n"

    // Limitations
    report += "## Limitations\n\n"
    report += "- Data availability varies by year and region\n"
    report += "- Definition of 'professional player' may differ between countries\n"
    report += "- Regional data may have gaps or inconsistencies\n"
    report += "- Analysis does not account for socioeconomic factors\n\n"

    // Save report
    WRITE_FILE("output/analysis_report.md", report)

    PRINT "Report saved to output/analysis_report.md"

END FUNCTION
```

## Error Handling and Edge Cases

```
// Handle empty datasets
IF DATASET_IS_EMPTY:
    PRINT "Error: No data available for analysis"
    EXIT

// Handle missing countries
IF COUNTRY_NOT_IN_DATA:
    PRINT "Warning: Missing data for " + COUNTRY
    CONTINUE_WITH_AVAILABLE_DATA

// Handle division by zero
IF POPULATION == 0:
    SET_RATIO_TO_ZERO
    LOG_WARNING("Zero population encountered")

// Handle negative values
IF VALUE < 0:
    PRINT "Warning: Negative value detected, setting to 0"
    VALUE = 0

// Handle file I/O errors
TRY:
    PERFORM_FILE_OPERATION
CATCH FileNotFoundError:
    PRINT "File not found"
    CREATE_SAMPLE_DATA
CATCH PermissionError:
    PRINT "Permission denied"
    EXIT
```

## Program Execution Order

```
1. Initialize constants and configurations
2. Load raw data files
3. Validate data structure and content
4. Preprocess and clean data
5. Integrate datasets
6. Calculate derived metrics
7. Perform statistical analysis
8. Create visualizations
9. Generate comprehensive report
10. Save all outputs
11. Display summary to user
```
