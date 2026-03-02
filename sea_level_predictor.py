import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # Import data
    df = pd.read_csv("epa-sea-level.csv")

    # Create scatter plot
    plt.scatter(df["Year"], df["CSIRO Adjusted Sea Level"])

    # First line of best fit (all data)
    slope, intercept, r, p, std_err = linregress(
        df["Year"], df["CSIRO Adjusted Sea Level"]
    )

    years_extended = pd.Series(range(1880, 2051))
    plt.plot(years_extended, intercept + slope * years_extended, 'r')

    # Second line of best fit (from year 2000 onward)
    df_recent = df[df["Year"] >= 2000]

    slope2, intercept2, r2, p2, std_err2 = linregress(
        df_recent["Year"], df_recent["CSIRO Adjusted Sea Level"]
    )

    years_extended_recent = pd.Series(range(2000, 2051))
    plt.plot(years_extended_recent,
             intercept2 + slope2 * years_extended_recent,
             'g')

    # Labels and title
    plt.xlabel("Year")
    plt.ylabel("Sea Level (inches)")
    plt.title("Rise in Sea Level")

    plt.savefig("sea_level_plot.png")
    return plt.gca()