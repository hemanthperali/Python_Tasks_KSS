#===========================================================
"""
PROJECT TITLE: IGN - Game Reviews Data Analytics
Dataset : ign.csv
Install dependencies:
    pip install pandas numpy matplotlib
"""
#===========================================================

# ============================================================
# COMMON IMPORTS AND FILE CONFIGURATION
# ============================================================
from pathlib import Path           #Used to work with files, folders and their locations

import matplotlib.pyplot as plt    #For generating all required plots (Line Graphs, Bar Charts, Pie Charts, Stacked Bar Charts).
import numpy as np                 #Specifically for numerical calculations like yearly growth .
import pandas as pd                #For all data manipulation, filtering, aggregation, and feature engineering tasks.


# CSV file must be in the same directory as this Python file.
CSV_FILE = Path("ign.csv")

# Folder where all graphs will be saved
GRAPH_FOLDER = Path("graphs")
GRAPH_FOLDER.mkdir(exist_ok=True)

# ============================================================
# COMMON FUNCTION: LOAD AND PREPROCESS THE DATASET
# ============================================================

def load_and_clean_data():
    """Load IGN data and perform the cleaning required by Scenario 1."""

    # Load the CSV file into a Pandas DataFrame.
    if not CSV_FILE.exists():
        raise FileNotFoundError(
            f"Could not find {CSV_FILE.resolve()}. "
            "Place ign.csv in the same directory as this script."
        )

    data = pd.read_csv(CSV_FILE)

    # Display the original dataset before cleaning.
    print("\nOriginal first five rows:")
    print(data.head())

    print("\nOriginal last five rows:")
    print(data.tail())

    print("\nOriginal dataset shape:")
    print(data.shape)

    # Remove the unnecessary index column if it exists.
    data.drop(columns=["Unnamed: 0"], inplace=True, errors="ignore")

    # Confirm that all columns required by the scenarios are present.
    required_columns = [
        "score",
        "genre",
        "platform",
        "release_year",
        "release_month",
        "release_day",
        "editors_choice",
    ]
    missing_columns = [column for column in required_columns if column not in data.columns]

    if missing_columns:
        raise ValueError(f"Required columns are missing from ign.csv: {missing_columns}")

    # Convert score and release-date fields to numeric values.
    # Invalid values become NaN and are handled below where appropriate.
    numeric_columns = ["score", "release_year", "release_month", "release_day"]
    for column in numeric_columns:
        data[column] = pd.to_numeric(data[column], errors="coerce")

    # Fill missing score values with the score column mean.
    if data["score"].notna().any():
        data["score"] = data["score"].fillna(data["score"].mean())

    # Fill missing genre values with the most frequent genre.
    genre_modes = data["genre"].mode(dropna=True)
    if not genre_modes.empty:
        data["genre"] = data["genre"].fillna(genre_modes.iloc[0])

    # Use nullable integer types so missing dates remain missing,
    # rather than being converted to an incorrect integer.
    for column in ["release_year", "release_month", "release_day"]:
        data[column] = data[column].round().astype("Int64")

    # Ensure score is a floating-point column.
    data["score"] = data["score"].astype(float)

    return data


# Load and clean the dataset once. Each scenario uses this DataFrame.
df = load_and_clean_data()


# ============================================================
# SCENARIO 1: DATA LOADING & PREPROCESSING
# ============================================================
'''�� Tasks:
1. Load the dataset using Pandas.
2. Display:
○ First 5 rows (head())
○ Last 5 rows (tail())
○ Shape of dataset
3. Remove the unnecessary column:
○ "Unnamed: 0" (index column)
4. Check for missing values in:
○ score, genre, platform
5. Handle missing values:
○ Fill numeric column score with mean
○ Fill categorical column genre with mode
6. Ensure correct data types:
○ score → float
○ release_year, release_month, release_day → integer'''
# =============================================================
def scenario_1():
    """Display the dataset structure and verify preprocessing."""

    print("\n" + "=" * 65)
    print("SCENARIO 1: DATA LOADING & PREPROCESSING")
    print("=" * 65)

    # Display the first five rows.
    print("\nFirst five rows:")
    print(df.head())       

    # Display the last five rows.
    print("\nLast five rows:")
    print(df.tail())

    # Display the number of rows and columns.
    print("\nDataset shape:")
    print(df.shape)

    # Display all column names.
    print("\nColumn names:")
    print(df.columns.tolist())    #Converts column names into a Python list.

    # Check missing values in the requested columns.
    print("\nMissing values in score, genre and platform:")
    print(df[["score", "genre", "platform"]].isnull().sum())     #Checks for missing values and counts missing values in each selected column.

    # Display the data types after preprocessing.
    print("\nData types after cleaning:")
    print(df.dtypes)

# ============================================================
# SCENARIO 2: LINE GRAPH (SCORE TREND) + SAVE
# ============================================================
'''�� Tasks:
1. Group data by release_year.
2. Calculate average score per year using Pandas.
3. Convert results into NumPy arrays.
4. Plot a line graph:
○ X-axis → release_year
○ Y-axis → average score
5. Add:
○ Title: "Average Game Score Over Years"
○ Axis labels
6. Save the graph: plt.savefig("avg_score_trend.png")'''
#============================================================

def scenario_2():
    """Plot the average game score for each release year."""

    print("\n" + "=" * 65)
    print("SCENARIO 2: LINE GRAPH - AVERAGE GAME SCORE TREND")
    print("=" * 65)

    # Remove records without a release year or score for this analysis.
    valid_data = df.dropna(subset=["release_year", "score"])     #Removes rows with missing release years or scores for this analysis.

    # Group games by release year and calculate the average score.
    yearly_average = (
        valid_data.groupby("release_year")["score"]       #Groups games according to release year.
        .mean()                                           #Calculates the average score for each year.
        .sort_index()                                     #Sorts the years in ascending order.
    )

    # Convert the grouped Pandas results into NumPy arrays.
    years = yearly_average.index.to_numpy(dtype=int)
    average_scores = yearly_average.to_numpy(dtype=float)

    if len(years) == 0:
        print("No valid release-year and score data is available.")
        return

    # Draw the line graph.
    plt.figure(figsize=(12, 6))
    plt.plot(years, average_scores, marker="o", linestyle="-")

    # Add the requested title and axis labels.
    plt.title("Average Game Score Over Years")
    plt.xlabel("Release Year")
    plt.ylabel("Average Score")
    plt.grid(True, alpha=0.3)

    # Save the graph in the graphs folder.
    plt.tight_layout()
    plt.savefig(GRAPH_FOLDER/ "avg_score_trend.png", dpi=300)
    plt.show()
    plt.close()

    # Identify the year or years with the highest average score.
    highest_score = yearly_average.max()
    highest_years = yearly_average[yearly_average == highest_score].index.tolist()

    print("\nYear(s) with the highest average score:", highest_years)
    print("Highest average score:", round(float(highest_score), 2))

    # Compare the first and last yearly averages to describe the overall trend.
    if len(average_scores) > 1:
        if average_scores[-1] > average_scores[0]:
            print("Overall first-to-last trend: Increasing")
        elif average_scores[-1] < average_scores[0]:
            print("Overall first-to-last trend: Decreasing")
        else:
            print("Overall first-to-last trend: Stable")

    print(f"Graph saved to: {GRAPH_FOLDER / 'avg_score_trend.png'}")


# ============================================================
# SCENARIO 3: FILTERING + BAR CHART + SAVE
# ============================================================
'''�� Tasks:
1. Filter dataset where:
○ score > 7
2. Count number of high-rated games per platform.
3. Select top 10 platforms using Pandas.
4. Convert data into NumPy arrays.
5. Plot a bar chart:
○ X-axis → platform
○ Y-axis → count of games
6. Rotate x-axis labels for readability.
Save the graph: plt.savefig("top_platforms_bar.png")'''
#=============================================================

def scenario_3():
    """Compare the ten platforms with the most games scoring above 7."""

    print("\n" + "=" * 65)
    print("SCENARIO 3: FILTERING & BAR CHART - TOP 10 PLATFORMS")
    print("=" * 65)

    # Select games with a score greater than 7 and a known platform.
    high_rated_games = df[
        (df["score"] > 7) & (df["platform"].notna())          #Checks that a value is not missing.
    ]

    # Count high-rated games for each platform.
    platform_counts = high_rated_games["platform"].value_counts()

    # Select the ten platforms with the highest counts.
    top_10_platforms = platform_counts.head(10)

    # Convert platform names and counts into NumPy arrays.
    platforms = top_10_platforms.index.to_numpy()
    game_counts = top_10_platforms.to_numpy(dtype=int)

    if len(platforms) == 0:
        print("No high-rated games with a known platform were found.")
        return

    # Draw the bar chart.
    plt.figure(figsize=(12, 6))
    plt.bar(platforms, game_counts)

    # Add title and axis labels.
    plt.title("Top 10 Platforms with Games Scoring Above 7")
    plt.xlabel("Platform")
    plt.ylabel("Number of High-Rated Games")

    # Rotate platform labels to make them easier to read.
    plt.xticks(rotation=45, ha="right")

    # Save the graph.
    plt.tight_layout()
    plt.savefig(GRAPH_FOLDER / "top_platforms_bar.png", dpi=300)
    plt.show()
    plt.close()

    print("\nTop 10 platforms and their high-rated game counts:")
    print(top_10_platforms)

    print(f"Graph saved to: {GRAPH_FOLDER / 'top_platforms_bar.png'}")


# ============================================================
# SCENARIO 4: AGGREGATION + PIE CHART + SAVE
# ============================================================
'''�� Tasks:
1. Count the number of games per genre.
2. Select top 5 genres using Pandas.
3. Prepare labels and values.
4. Plot a pie chart:
○ Labels → genre
○ Values → count
5. Add percentage labels (autopct).
Save the graph: plt.savefig("genre_distribution.png")'''
#=============================================================

def scenario_4():
    """Show the distribution of games across the top five genres."""

    print("\n" + "=" * 65)
    print("SCENARIO 4: AGGREGATION & PIE CHART - GENRE DISTRIBUTION")
    print("=" * 65)

    # Count the number of games in each genre.
    genre_counts = df["genre"].dropna().value_counts()       #Counts how many times each platform appears.

    # Select the five most common genres.
    top_5_genres = genre_counts.head(5)

    # Prepare genre labels and their corresponding counts.
    genre_labels = top_5_genres.index.to_numpy()
    genre_values = top_5_genres.to_numpy(dtype=int)

    if len(genre_values) == 0:
        print("No genre data is available.")
        return

    # Draw a pie chart and show each genre's percentage.
    plt.figure(figsize=(8, 8))
    plt.pie(
        genre_values,
        labels=genre_labels,
        autopct="%1.1f%%",
        startangle=90,
    )

    # Add a title and keep the pie chart circular.
    plt.title("Distribution of Top 5 Game Genres")
    plt.axis("equal")

    # Save the graph.
    plt.tight_layout()
    plt.savefig(GRAPH_FOLDER / "genre_distribution.png", dpi=300)
    plt.show()
    plt.close()

    print("\nTop five genres:")
    print(top_5_genres)

    print(f"Graph saved to: {GRAPH_FOLDER / 'genre_distribution.png'}")


# ============================================================
# SCENARIO 5: ADVANCED ANALYSIS + MULTIPLE GRAPHS
# ============================================================

def scenario_5():
    """Create score categories, calculate yearly changes and plot insights."""

    print("\n" + "=" * 65)
    print("SCENARIO 5: ADVANCED ANALYSIS - MULTIPLE GRAPHS & INSIGHTS")
    print("=" * 65)

    # Work on a copy so feature creation does not alter the shared DataFrame.
    analysis_data = df.copy()

    # --------------------------------------------------------
    # PART 1: FEATURE ENGINEERING
    # --------------------------------------------------------
    '''�� Part 1: Feature Engineering
        1. Create a new column:
        ○ score_category:
    ■ score >= 9 → "Excellent"
    ■ 7 <= score < 9 → "Good"
    ■ < 7 → "Average"
    2. Convert editors_choice:
    ○ Y → 1, N → 0'''
    #---------------------------------------------------------

    # Assign each game to a score category using the requested conditions.
    analysis_data["score_category"] = np.select(
        [
            analysis_data["score"] >= 9,
            (analysis_data["score"] >= 7) & (analysis_data["score"] < 9),
        ],
        [
            "Excellent",
            "Good",
        ],
        default="Average",
    )

    # Convert editor's choice values: Y becomes 1 and N becomes 0.
    analysis_data["editors_choice_numeric"] = (
        analysis_data["editors_choice"]
        .astype("string")
        .str.strip()
        .str.upper()
        .map({"Y": 1, "N": 0})
    )

    print("\nScore category counts:")
    print(analysis_data["score_category"].value_counts())

     # --------------------------------------------------------
    # PART 2: NUMPY ANALYSIS - YEARLY SCORE GROWTH
    # --------------------------------------------------------
    '''Use NumPy to:
    ○ Calculate yearly score growth using np.diff() on average yearly score'''
    #----------------------------------------------------------

    # Calculate average score for every release year.
    yearly_average = (
        analysis_data.dropna(subset=["release_year", "score"])
        .groupby("release_year")["score"]
        .mean()
        .sort_index()
    )

    # Convert yearly averages to NumPy arrays.
    years = yearly_average.index.to_numpy(dtype=int)
    average_scores = yearly_average.to_numpy(dtype=float)

    # np.diff() calculates the change between consecutive yearly averages.
    yearly_score_growth = np.diff(average_scores)

    print("\nYearly average scores:")
    print(yearly_average)

    if len(yearly_score_growth) > 0:
        # Each difference corresponds to the change from one year to the next.
        growth_results = pd.DataFrame({
            "From Year": years[:-1],
            "To Year": years[1:],
            "Average Score Change": yearly_score_growth,
        })

        print("\nYearly score growth calculated using np.diff():")
        print(growth_results)

        # Identify the largest increase and largest decrease.
        highest_growth = growth_results.loc[
            growth_results["Average Score Change"].idxmax()
        ]
        largest_decline = growth_results.loc[
            growth_results["Average Score Change"].idxmin()
        ]

        print("\nLargest yearly score increase:")
        print(highest_growth)

        print("\nLargest yearly score decrease:")
        print(largest_decline)
    else:
        print("\nNot enough yearly data to calculate np.diff().")

    # --------------------------------------------------------
    # PART 3A: LINE GRAPH - AVERAGE SCORE PER YEAR
    # --------------------------------------------------------
    '''�� Line Graph
      4. Plot trend of:
      ○ Average score per release_year
      �� Stacked Bar Chart
      5. Show count of:
      ○ score_category per release_year
      �� Histogram
       6. Plot distribution of:
       ○ score'''
    #----------------------------------------------------------
    
    if len(years) > 0:
        plt.figure(figsize=(12, 6))
        plt.plot(years, average_scores, marker="o", linestyle="-")

        plt.title("Average Game Score Over Years")
        plt.xlabel("Release Year")
        plt.ylabel("Average Score")
        plt.grid(True, alpha=0.3)

        # Save the yearly score trend graph.
        plt.tight_layout()
        plt.savefig(GRAPH_FOLDER/ "score_trend.png", dpi=300)
        plt.show()
        plt.close()

    # --------------------------------------------------------
    # PART 3B: STACKED BAR CHART - SCORE CATEGORY PER YEAR
    # --------------------------------------------------------

    # Create a table containing score-category counts for each year.
    category_by_year = pd.crosstab(
        analysis_data["release_year"],
        analysis_data["score_category"],
    )

    # Keep category order consistent, even if a category has no records.
    category_by_year = category_by_year.reindex(
        columns=["Average", "Good", "Excellent"],
        fill_value=0,
    )

    if not category_by_year.empty:
        # Plot category counts as a stacked bar chart.
        axis = category_by_year.plot(
            kind="bar",
            stacked=True,
            figsize=(14, 7),
        )

        axis.set_title("Score Categories by Release Year")
        axis.set_xlabel("Release Year")
        axis.set_ylabel("Number of Games")
        axis.legend(title="Score Category")

        plt.xticks(rotation=45, ha="right")

        # Save the stacked bar chart.
        plt.tight_layout()
        plt.savefig(GRAPH_FOLDER/ "score_category_stacked.png", dpi=300)
        plt.show()
        plt.close()

    # --------------------------------------------------------
    # PART 3C: HISTOGRAM - SCORE DISTRIBUTION
    # --------------------------------------------------------

    # Convert valid scores into a NumPy array.
    score_values = analysis_data["score"].dropna().to_numpy(dtype=float)

    if len(score_values) > 0:
        # Plot the frequency distribution of game scores.
        plt.figure(figsize=(10, 6))
        plt.hist(score_values, bins=20, edgecolor="black")

        plt.title("Distribution of Game Scores")
        plt.xlabel("Score")
        plt.ylabel("Frequency")

        # Save the score distribution histogram.
        plt.tight_layout()
        plt.savefig(GRAPH_FOLDER / "score_distribution.png", dpi=300)
        plt.show()
        plt.close()

    # --------------------------------------------------------
    # PART 4: INSIGHTS AND SAVE GRAPHS
    # --------------------------------------------------------

    # Find the year or years with the highest average score.
    if not yearly_average.empty:
        highest_average = yearly_average.max()
        highest_score_years = yearly_average[
            yearly_average == highest_average
        ].index.tolist()

        print("\nYear(s) with the highest average score:")
        print(highest_score_years)
        print("Highest average score:", round(float(highest_average), 2))

        # Compare first and last yearly averages as a simple overall trend.
        if len(yearly_average) > 1:
            first_average = yearly_average.iloc[0]
            last_average = yearly_average.iloc[-1]

            print("\nDid average scores increase over time?")
            if last_average > first_average:
                print("Yes, the last year's average is higher than the first year's.")
            elif last_average < first_average:
                print("No, the last year's average is lower than the first year's.")
            else:
                print("The first and last yearly averages are equal.")

    # Define a high score as 7 or above, consistent with the Good/Excellent
    # score categories in this scenario.
    analysis_data["high_score"] = (
        analysis_data["score"] >= 7
    ).astype(int)

    # Compare editor's choice (Y=1, N=0) with the high-score indicator.
    correlation_data = analysis_data[
        ["editors_choice_numeric", "high_score"]
    ].dropna()

    if (
        len(correlation_data) > 1
        and correlation_data["editors_choice_numeric"].nunique() > 1
        and correlation_data["high_score"].nunique() > 1
    ):
        correlation_value = correlation_data[
            "editors_choice_numeric"
        ].corr(correlation_data["high_score"])

        print("\nCorrelation between editor's choice and score >= 7:")
        print(round(float(correlation_value), 4))
        print(
            "A positive value means editor's choice is associated with "
            "a higher likelihood of a score >= 7."
        )
    else:
        print(
            "\nCorrelation could not be calculated because there are not "
            "enough valid records or variation in the compared columns."
        )

   
    print("Graphs saved:")
    print(f"- {GRAPH_FOLDER/ 'score_trend.png'}")
    print(f"- {GRAPH_FOLDER / 'score_category_stacked.png'}")
    print(f"- {GRAPH_FOLDER / 'score_distribution.png'}")


# ============================================================
# MAIN PROGRAM: RUN EACH SCENARIO SEPARATELY OR ALL TOGETHER
# ============================================================

if __name__ == "__main__":

    # Uncomment only the scenario you want to execute individually.
    # scenario_1()
    # scenario_2()
    # scenario_3()
    # scenario_4()
    # scenario_5()

    # Run all five scenarios in sequence.
    scenario_1()
    scenario_2()
    scenario_3()
    scenario_4()
    scenario_5()

