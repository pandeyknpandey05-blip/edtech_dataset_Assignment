# ==========================================================
# DATA CLEANING, TRANSFORMATION AND VISUALIZATION
# PW ASSIGNMENT - QUESTION 1 TO QUESTION 15
# ==========================================================


# LIBRARIES
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from tkinter import Tk, filedialog


# ==========================================================
# QUESTION 1 - NUMPY ARRAY OPERATIONS
# ==========================================================

print("\n========== QUESTION 1 ==========")

arr = np.arange(10, 101, 10)

print("Array:", arr)
print("Shape:", arr.shape)
print("Datatype:", arr.dtype)
print("Maximum:", np.max(arr))
print("Minimum:", np.min(arr))
print("Average:", np.mean(arr))


# ==========================================================
# QUESTION 2 - 2D NUMPY ARRAY
# ==========================================================

print("\n========== QUESTION 2 ==========")

arr2 = np.arange(1, 17).reshape(4, 4)

print("Original Array:")
print(arr2)

print("Second Row:")
print(arr2[1, :])

print("Third Column:")
print(arr2[:, 2])

arr2[arr2 % 2 == 0] = 0

print("After Replacing Even Numbers:")
print(arr2)

print("Sum of Each Row:")
print(np.sum(arr2, axis=1))


# ==========================================================
# LOAD REAL ESTATE DATASET
# ==========================================================

root = Tk()
root.withdraw()

file_path = filedialog.askopenfilename(
    title="Select Real Estate Dataset",
    filetypes=[("CSV Files", "*.csv")]
)

root.destroy()

if not file_path:
    print("No file selected. Please run the program again.")

else:

    df = pd.read_csv(file_path)


    # ======================================================
    # QUESTION 3 - DATASET INSPECTION
    # ======================================================

    print("\n========== QUESTION 3 ==========")

    print("\nFirst 10 Records:")
    print(df.head(10))

    print("\nLast 10 Records:")
    print(df.tail(10))

    print("\nDataset Shape:")
    print(df.shape)

    print("\nColumn Names:")
    print(df.columns.tolist())

    print("\nData Types:")
    print(df.dtypes)

    print("\nDataset Information:")
    df.info()

    print("\nSummary Statistics:")
    print(df.describe())


    # ======================================================
    # QUESTION 4 - DATA QUALITY ISSUES
    # ======================================================

    print("\n========== QUESTION 4 ==========")

    print("\nTotal Missing Values:")
    print(df.isnull().sum().sum())

    print("\nMissing Values by Column:")
    print(df.isnull().sum())

    print("\nPercentage of Missing Values:")
    print((df.isnull().sum() / len(df)) * 100)

    print("\nTotal Duplicate Records:")
    print(df.duplicated().sum())

    print("\nDuplicate Records:")
    print(df[df.duplicated()])


    # ======================================================
    # QUESTION 5 - TEXT DATA CLEANING
    # ======================================================

    print("\n========== QUESTION 5 ==========")

    print("\nUnique City Values Before Cleaning:")
    print(df["City"].unique())

    print("\nUnique Furnishing Values Before Cleaning:")
    print(df["Furnishing"].unique())

    # Remove leading and trailing spaces
    df["City"] = df["City"].str.strip()
    df["Furnishing"] = df["Furnishing"].str.strip()

    # Convert text into title case
    df["City"] = df["City"].str.title()
    df["Furnishing"] = df["Furnishing"].str.title()

    print("\nCleaned Unique City Values:")
    print(df["City"].unique())

    print("\nCleaned Unique Furnishing Values:")
    print(df["Furnishing"].unique())


    # ======================================================
    # QUESTION 6 - HANDLING MISSING VALUES
    # ======================================================

    print("\n========== QUESTION 6 ==========")

    numerical_cols = df.select_dtypes(include="number").columns
    categorical_cols = df.select_dtypes(exclude="number").columns

    print("\nNumerical Columns:")
    print(list(numerical_cols))

    print("\nCategorical Columns:")
    print(list(categorical_cols))

    # Fill numerical missing values with median
    for col in numerical_cols:
        df[col] = df[col].fillna(df[col].median())

    # Fill categorical missing values with mode
    for col in categorical_cols:
        mode_value = df[col].mode()

        if not mode_value.empty:
            df[col] = df[col].fillna(mode_value[0])

    print("\nMissing Values After Treatment:")
    print(df.isnull().sum())

    print("\nUpdated Dataset Information:")
    df.info()


    # ======================================================
    # QUESTION 7 - HANDLING INVALID NUMERICAL VALUES
    # ======================================================

    print("\n========== QUESTION 7 ==========")

    # Negative prices
    print("\nNegative Price Count:")
    print((df["Price_INR"] < 0).sum())

    valid_prices = df.loc[df["Price_INR"] > 0, "Price_INR"]

    if not valid_prices.empty:
        price_median = valid_prices.median()
        df.loc[df["Price_INR"] < 0, "Price_INR"] = price_median

    print("\nNegative Prices After Correction:")
    print((df["Price_INR"] < 0).sum())

    # Zero area
    print("\nZero Area Count:")
    print((df["Area_sqft"] == 0).sum())

    valid_area = df.loc[df["Area_sqft"] > 0, "Area_sqft"]

    if not valid_area.empty:
        area_median = valid_area.median()
        df.loc[df["Area_sqft"] == 0, "Area_sqft"] = area_median

    print("\nZero Area After Correction:")
    print((df["Area_sqft"] == 0).sum())

    # Bedrooms greater than 5
    print("\nBedrooms Greater Than 5:")
    print((df["Bedrooms"] > 5).sum())

    valid_bedrooms = df.loc[
        (df["Bedrooms"] >= 1) & (df["Bedrooms"] <= 5),
        "Bedrooms"
    ]

    if not valid_bedrooms.empty:
        bedroom_median = valid_bedrooms.median()
        df.loc[df["Bedrooms"] > 5, "Bedrooms"] = bedroom_median

    print("\nBedrooms Greater Than 5 After Correction:")
    print((df["Bedrooms"] > 5).sum())


    # ======================================================
    # QUESTION 8 - REMOVING DUPLICATE RECORDS
    # ======================================================

    print("\n========== QUESTION 8 ==========")

    print("\nShape Before Removing Duplicates:")
    print(df.shape)

    df = df.drop_duplicates(keep="first")

    print("\nShape After Removing Duplicates:")
    print(df.shape)

    df = df.reset_index(drop=True)

    print("\nShape After Resetting Index:")
    print(df.shape)

    print("\nRemaining Duplicate Records:")
    print(df.duplicated().sum())


    # ======================================================
    # QUESTION 9 - FEATURE ENGINEERING
    # ======================================================

    print("\n========== QUESTION 9 ==========")

    # Price per Square Foot
    df["Price_per_Sqft"] = df["Price_INR"] / df["Area_sqft"]

    # Property Age
    current_year = pd.Timestamp.today().year
    df["Property_Age"] = current_year - df["Year_Built"]

    # Luxury Property
    df["Luxury_Property"] = np.where(
        df["Price_INR"] > 30000000,
        "Yes",
        "No"
    )

    # Property Size
    df["Property_Size"] = np.where(
        df["Area_sqft"] <= 1000,
        "Small",
        np.where(
            df["Area_sqft"] <= 2500,
            "Medium",
            "Large"
        )
    )

    print("\nFirst 10 Records After Feature Engineering:")
    print(df.head(10))


    # ======================================================
    # QUESTION 10 - FILTERING DATA
    # ======================================================

    print("\n========== QUESTION 10 ==========")

    filtered_data = df[
        (df["City"].isin(["Mumbai", "Bengaluru"])) &
        (df["Price_INR"] > 50000000) &
        (df["Area_sqft"] > 1500) &
        (df["Status"] == "Available")
    ]

    print("\nFiltered Properties:")
    print(filtered_data)

    print("\nTotal Filtered Properties:")
    print(len(filtered_data))


    # ======================================================
    # QUESTION 11 - AVERAGE PROPERTY PRICE BY CITY
    # ======================================================

    print("\n========== QUESTION 11 ==========")

    average_price = df.groupby("City")["Price_INR"].mean()

    print("\nAverage Property Price by City:")
    print(average_price)


    # ======================================================
    # QUESTION 12 - MIN-MAX NORMALIZATION
    # ======================================================

    print("\n========== QUESTION 12 ==========")

    min_price = df["Price_INR"].min()
    max_price = df["Price_INR"].max()

    if max_price != min_price:
        df["Price_Normalized"] = (
            (df["Price_INR"] - min_price) /
            (max_price - min_price)
        )
    else:
        df["Price_Normalized"] = 0

    print("\nPrice Normalization:")
    print(df[["Price_INR", "Price_Normalized"]].head(10))


    # ======================================================
    # QUESTION 13 - Z-SCORE STANDARDIZATION
    # ======================================================

    print("\n========== QUESTION 13 ==========")

    area_mean = df["Area_sqft"].mean()
    area_std = df["Area_sqft"].std()

    if area_std != 0:
        df["Area_Standardized"] = (
            (df["Area_sqft"] - area_mean) / area_std
        )
    else:
        df["Area_Standardized"] = 0

    print("\nArea Standardization:")
    print(df[["Area_sqft", "Area_Standardized"]].head(10))


    # ======================================================
    # QUESTION 14 - BOXPLOT FOR OUTLIER DETECTION
    # ======================================================

    print("\n========== QUESTION 14 ==========")

    plt.figure(figsize=(8, 5))

    plt.boxplot(df["Area_sqft"])

    plt.title("Boxplot of Property Area")
    plt.ylabel("Area in Square Feet")
    plt.xlabel("Property Area")

    plt.grid(True)
    plt.show()


    # ======================================================
    # QUESTION 15 - BUSINESS ANALYSIS AND VISUALIZATION
    # ======================================================

    print("\n========== QUESTION 15 ==========")

    # Top 5 Cities by Average Property Price
    top_5_cities = (
        df.groupby("City")["Price_INR"]
        .mean()
        .sort_values(ascending=False)
        .head(5)
    )

    print("\nTop 5 Cities by Average Property Price:")
    print(top_5_cities)

    # Average Property Area by Property Type
    average_area = (
        df.groupby("Property_Type")["Area_sqft"]
        .mean()
        .sort_values(ascending=False)
    )

    print("\nAverage Property Area by Property Type:")
    print(average_area)

    # Bar Chart - Average Property Price by City
    city_average_price = (
        df.groupby("City")["Price_INR"]
        .mean()
        .sort_values(ascending=False)
    )

    plt.figure(figsize=(10, 6))

    city_average_price.plot(kind="bar")

    plt.title("Average Property Price by City")
    plt.xlabel("City")
    plt.ylabel("Average Property Price (INR)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.grid(axis="y")

    plt.show()

    # Business Insights
    print("\nBusiness Insights:")

    highest_city = city_average_price.idxmax()
    lowest_city = city_average_price.idxmin()

    largest_property_type = average_area.idxmax()

    print(
        "1. " + highest_city +
        " has the highest average property price, while " +
        lowest_city +
        " has the lowest average property price."
    )

    print(
        "2. " + largest_property_type +
        " has the highest average property area."
    )

    print("\n========== ASSIGNMENT COMPLETED ==========")
