"""
=============================================================================
Module: src/generate_visualizations.py
Project: NoticeSenseAI
Description: Generates all mandatory and advanced EDA visualizations required
             by the project specification (Phase 1 Part E & Mandatory Visualizations).
             Saves high-resolution PNGs to screenshots/ and assets/screenshots/.
=============================================================================
"""

import os
import sys
sys.path.insert(0, os.path.abspath("."))

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Configure aesthetic style
plt.style.use("seaborn-v0_8-whitegrid" if "seaborn-v0_8-whitegrid" in plt.style.available else "default")
plt.rcParams["font.family"] = "sans-serif"
plt.rcParams["font.size"] = 10
plt.rcParams["axes.titlesize"] = 12
plt.rcParams["axes.titleweight"] = "bold"
plt.rcParams["axes.labelsize"] = 10
plt.rcParams["figure.dpi"] = 300

os.makedirs("screenshots", exist_ok=True)
os.makedirs("assets/screenshots", exist_ok=True)


def load_fused_data():
    csv_path = "data/fused_dataset.csv"
    if not os.path.exists(csv_path):
        raise FileNotFoundError(f"{csv_path} not found.")
    return pd.read_csv(csv_path)


def save_fig(fig, filename):
    for dir_path in ["screenshots", "assets/screenshots"]:
        out_path = os.path.join(dir_path, filename)
        fig.savefig(out_path, dpi=300, bbox_inches="tight")
    print(f"[Chart Saved] -> screenshots/{filename}")


def generate_all_eda_charts():
    df = load_fused_data()
    print(f"Loaded fused dataset with shape {df.shape}")

    # =========================================================================
    # 1. Distribution Visualization (Univariate Analysis)
    # Histogram + KDE of Forecasted Maximum Temperature & Fee Amount
    # =========================================================================
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    
    # Subplot A: Temperature Distribution
    sns.histplot(df["Temperature_Max_C"], kde=True, ax=axes[0], color="#2563EB", bins=8, edgecolor="black", alpha=0.7)
    mean_temp = df["Temperature_Max_C"].mean()
    median_temp = df["Temperature_Max_C"].median()
    axes[0].axvline(mean_temp, color="#DC2626", linestyle="--", linewidth=1.5, label=f"Mean: {mean_temp:.1f}°C")
    axes[0].axvline(median_temp, color="#16A34A", linestyle=":", linewidth=1.5, label=f"Median: {median_temp:.1f}°C")
    axes[0].set_title("Univariate Distribution: Forecasted Maximum Temperature (°C)")
    axes[0].set_xlabel("Temperature Max (°C)")
    axes[0].set_ylabel("Notice Frequency")
    axes[0].legend()
    
    # Subplot B: Fee Amount Distribution
    sns.histplot(df["Fee_Amount_INR"], kde=True, ax=axes[1], color="#7C3AED", bins=10, edgecolor="black", alpha=0.7)
    mean_fee = df["Fee_Amount_INR"].mean()
    median_fee = df["Fee_Amount_INR"].median()
    axes[1].axvline(mean_fee, color="#DC2626", linestyle="--", linewidth=1.5, label=f"Mean: ₹{mean_fee:,.0f}")
    axes[1].axvline(median_fee, color="#16A34A", linestyle=":", linewidth=1.5, label=f"Median: ₹{median_fee:,.0f}")
    axes[1].set_title("Univariate Distribution: Circular Fee Amounts (INR)")
    axes[1].set_xlabel("Fee Amount (₹)")
    axes[1].set_ylabel("Notice Frequency")
    axes[1].legend()

    plt.tight_layout()
    save_fig(fig, "07_eda_univariate_distribution.png")
    plt.close(fig)

    # =========================================================================
    # 2. Boxplot (Univariate & Grouped Dispersion Analysis)
    # Boxplot of US Air Quality Index (US AQI) by Institution Venue
    # =========================================================================
    fig, ax = plt.subplots(figsize=(10, 6))
    
    palette = sns.color_palette("Set2", n_colors=df["Institution_Name"].nunique())
    sns.boxplot(
        data=df,
        x="Institution_Name",
        y="Air_Quality_Index_US_AQI",
        hue="Institution_Name",
        palette=palette,
        legend=False,
        ax=ax,
        showmeans=True,
        meanprops={"marker": "o", "markerfacecolor": "red", "markeredgecolor": "black", "markersize": "7"}
    )
    # Add EPA AQI Reference Zones
    ax.axhline(50, color="#10B981", linestyle="--", alpha=0.7, label="Good AQI (0-50)")
    ax.axhline(100, color="#F59E0B", linestyle="--", alpha=0.7, label="Moderate AQI (51-100)")
    ax.axhline(150, color="#EF4444", linestyle="--", alpha=0.7, label="Unhealthy for Sensitive Groups (101-150)")
    
    ax.set_title("Grouped Boxplot: Air Quality Index (US AQI) Dispersion across University Campuses")
    ax.set_xlabel("Academic Institution")
    ax.set_ylabel("Air Quality Index (US AQI)")
    ax.set_xticklabels(ax.get_xticklabels(), rotation=20, ha="right")
    ax.legend(loc="upper right")

    plt.tight_layout()
    save_fig(fig, "08_eda_univariate_boxplot.png")
    plt.close(fig)

    # =========================================================================
    # 3. Bivariate Relationship Visualization 1
    # Scatter Plot: Fee Amount (INR) vs Temperature Max (°C) by Notice Category
    # =========================================================================
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.scatterplot(
        data=df,
        x="Fee_Amount_INR",
        y="Temperature_Max_C",
        hue="Category",
        style="Category",
        s=120,
        alpha=0.85,
        palette="tab10",
        ax=ax
    )
    # Fit overall trendline
    sns.regplot(
        data=df,
        x="Fee_Amount_INR",
        y="Temperature_Max_C",
        scatter=False,
        ax=ax,
        color="#64748B",
        line_kws={"linestyle": "--", "linewidth": 1.5, "alpha": 0.6}
    )
    ax.set_title("Bivariate Analysis: Circular Fee Amount vs Forecasted Reporting Temperature")
    ax.set_xlabel("Fee Amount (₹ INR)")
    ax.set_ylabel("Forecasted Max Temperature (°C)")
    ax.legend(title="Notice Category", bbox_to_anchor=(1.02, 1), loc="upper left")

    plt.tight_layout()
    save_fig(fig, "09_eda_bivariate_weather_vs_fee.png")
    plt.close(fig)

    # =========================================================================
    # 4. Bivariate Relationship Visualization 2
    # Grouped Bar Chart: Average Air Quality (PM2.5, PM10, AQI) by Notice Category
    # =========================================================================
    cat_summary = df.groupby("Category")[["PM2_5_ug_m3", "PM10_ug_m3", "Air_Quality_Index_US_AQI"]].mean().reset_index()
    melted_summary = pd.melt(cat_summary, id_vars=["Category"], var_name="Pollutant_Metric", value_name="Concentration_Value")
    
    fig, ax = plt.subplots(figsize=(11, 6))
    sns.barplot(
        data=melted_summary,
        x="Category",
        y="Concentration_Value",
        hue="Pollutant_Metric",
        palette=["#3B82F6", "#10B981", "#F97316"],
        ax=ax
    )
    ax.set_title("Bivariate Analysis: Environmental Pollution Metrics across Academic Notice Categories")
    ax.set_xlabel("Academic Notice Category")
    ax.set_ylabel("Mean Level (µg/m³ / Index)")
    ax.set_xticklabels(ax.get_xticklabels(), rotation=20, ha="right")
    ax.legend(title="Environmental Indicator", loc="upper right")

    plt.tight_layout()
    save_fig(fig, "10_eda_bivariate_aqi_vs_category.png")
    plt.close(fig)

    # =========================================================================
    # 5. Multivariate Analysis: Correlation Heatmap
    # Cross-Correlation between Numerical Internal & External API Features
    # =========================================================================
    num_cols = [
        "Fee_Amount_INR",
        "Temperature_Max_C",
        "Temperature_Min_C",
        "Precipitation_mm",
        "Wind_Speed_Max_kmh",
        "PM2_5_ug_m3",
        "PM10_ug_m3",
        "Air_Quality_Index_US_AQI",
        "Notice_Duration_Days",
        "Campus_Travel_Advisory_Score"
    ]
    corr_matrix = df[num_cols].corr()

    fig, ax = plt.subplots(figsize=(10, 8))
    sns.heatmap(
        corr_matrix,
        annot=True,
        fmt=".2f",
        cmap="coolwarm",
        vmin=-1,
        vmax=1,
        square=True,
        linewidths=0.5,
        cbar_kws={"shrink": 0.8},
        ax=ax
    )
    ax.set_title("Multivariate Correlation Heatmap: Integrated Academic & Atmospheric Attributes")
    ax.set_xticklabels(ax.get_xticklabels(), rotation=45, ha="right")

    plt.tight_layout()
    save_fig(fig, "11_eda_multivariate_correlation_heatmap.png")
    plt.close(fig)

    # =========================================================================
    # 6. API–Original Data Fusion Insight Visualization
    # Travel Advisory Score vs Notice Urgency Days across Institutions
    # =========================================================================
    fig, ax = plt.subplots(figsize=(11, 6))
    
    scatter = ax.scatter(
        df["Notice_Duration_Days"],
        df["Campus_Travel_Advisory_Score"],
        c=df["Air_Quality_Index_US_AQI"],
        s=df["Fee_Amount_INR"] / 300 + 40,
        cmap="YlOrRd",
        alpha=0.85,
        edgecolors="black",
        linewidth=1
    )
    
    cbar = plt.colorbar(scatter, ax=ax)
    cbar.set_label("Air Quality Index (US AQI)")
    
    # Annotate critical high-risk quadrant
    ax.axhline(60, color="red", linestyle="--", alpha=0.6, label="High Environmental Impact Threshold")
    ax.axvline(7, color="blue", linestyle=":", alpha=0.6, label="Urgent Reporting Window (<7 Days)")
    
    ax.set_title("API Fusion Insight: Campus Travel Advisory vs Notice Reporting Urgency")
    ax.set_xlabel("Notice Urgency Window (Days between Issue & Deadline)")
    ax.set_ylabel("Campus Travel Advisory Index (0-100)")
    ax.legend(loc="upper right")

    plt.tight_layout()
    save_fig(fig, "12_eda_fused_insight_travel_advisory.png")
    plt.close(fig)

    print("\n[Success] All 6 mandatory EDA visualizations generated and saved.")


if __name__ == "__main__":
    generate_all_eda_charts()
