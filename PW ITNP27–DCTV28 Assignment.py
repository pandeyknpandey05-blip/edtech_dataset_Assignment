
# QUESTION 1
import numpy as np

arr = np.arange(10, 101, 10)

print("QUESTION 1")
print(arr)
print("Shape:", arr.shape)
print("Data Type:", arr.dtype)
print("Maximum:", arr.max())
print("Minimum:", arr.min())
print("Average:", arr.mean())


# QUESTION 2
arr2 = np.arange(1, 17).reshape(4, 4)

print("\nQUESTION 2")
print(arr2)

print("Second Row:", arr2[1])
print("Third Column:", arr2[:, 2])

arr2[arr2 % 2 == 0] = 0

print("After replacing even numbers with 0:")
print(arr2)

print("Sum of each row:", arr2.sum(axis=1))

# QUESTION 3: 

import pandas as pd

data = {
    "City": ["Mumbai", "Delhi", "Bengaluru", "Mumbai", "Pune"],
    "Price_INR": [5000000, 7500000, 6000000, 4500000, 3500000],
    "Area_sqft": [1200, 1500, 1400, 1100, 900],
    "Bedrooms": [2, 3, 3, 2, 1],
    "Furnishing": ["Furnished", "Semi-Furnished", "Unfurnished", "Furnished", "Unfurnished"]
}

df = pd.DataFrame(data)

print(df)
print(df.head(10))
print(df.tail(10))
print(df.shape)
print(df.columns)
print(df.dtypes)
df.info()
print(df.describe())

# QUESTION 4:
print(df.isnull().sum().sum())
print(df.isnull().sum())
print((df.isnull().sum() / len(df)) * 100)
print(df.duplicated().any())
print(df.duplicated().sum())
print(df[df.duplicated()])

# QUESTION 5:
print(df["City"].unique())
print(df["Furnishing"].unique())
df["City"] = df["City"].str.strip()

print(df["City"].unique())
df["Furnishing"] = df["Furnishing"].str.strip()

print(df["Furnishing"].unique())
df["City"] = df["City"].str.title()

print(df["City"].unique())
df["Furnishing"] = df["Furnishing"].str.title()

print(df["Furnishing"].unique())
print(df)

# QUESTION 6:
print("Numerical Columns:")
print(df.select_dtypes(include="number").columns)

print("Categorical Columns:")
print(df.select_dtypes(include=["str", "object"]).columns)
num_cols = df.select_dtypes(include="number").columns

for col in num_cols:
    df[col] = df[col].fillna(df[col].median())

print(df[num_cols].isnull().sum())
cat_cols = df.select_dtypes(include=["str", "object"]).columns

for col in cat_cols:
    df[col] = df[col].fillna(df[col].mode()[0])

print(df[cat_cols].isnull().sum())
print(df.isnull().sum())
df.info()

# QUESTION 7:
print((df["Price_INR"] < 0).sum())
median_price = df.loc[df["Price_INR"] > 0, "Price_INR"].median()

df.loc[df["Price_INR"] < 0, "Price_INR"] = median_price

print(df["Price_INR"])
print((df["Area_sqft"] == 0).sum())
# Replace Zero Area with Median

median_area = df.loc[df["Area_sqft"] > 0, "Area_sqft"].median()

df.loc[df["Area_sqft"] == 0, "Area_sqft"] = median_area

print(df["Area_sqft"])
print((df["Bedrooms"] > 5).sum())
median_bedrooms = df.loc[df["Bedrooms"] <= 5, "Bedrooms"].median()

df.loc[df["Bedrooms"] > 5, "Bedrooms"] = median_bedrooms

print(df["Bedrooms"])
print("Negative Prices:", (df["Price_INR"] < 0).sum())

print("Zero Area:", (df["Area_sqft"] == 0).sum())

print("Bedrooms above 5:", (df["Bedrooms"] > 5).sum())

# QUESTION 8:
print("Shape Before Removing Duplicates:", df.shape)
df = df.drop_duplicates(keep="first")

print(df.shape)
df = df.reset_index(drop=True)

print(df)
print("Duplicates Remaining:", df.duplicated().sum())

# QUESTION 9:

df["Property_Age"] = [5, 10, 3, 8, 2]
df["Property_Type"] = ["Apartment", "Villa", "Apartment", "Independent House", "Apartment"]
df["Property_Status"] = ["Available", "Sold", "Available", "Available", "Available"]
print(df)
df["Price_per_Sqft"] = df["Price_INR"] / df["Area_sqft"]
print(df.columns)
df["Luxury_Property"] = df["Price_INR"].apply(
    lambda x: "Yes" if x > 30000000 else "No"
)
print(df[["Price_INR", "Luxury_Property"]])
df["Property_Size"] = df["Area_sqft"].apply(
    lambda x: "Small" if x <= 1000
    else "Medium" if x <= 2500
    else "Large"
)
print(df[["Area_sqft", "Property_Size"]])
print(df.head(10))

# QUESTION 10:

filtered_df = df[
    (df["City"].isin(["Mumbai", "Bengaluru"])) &
    (df["Price_INR"] > 50000000) &
    (df["Area_sqft"] > 1500) &
    (df["Property_Status"] == "Available")
]

print(filtered_df)

# QUESTION 11:

city_avg_price = df.groupby("City")["Price_INR"].mean()

print(city_avg_price)

# QUESTION 12:

df["Price_Normalized"] = (
    (df["Price_INR"] - df["Price_INR"].min()) /
    (df["Price_INR"].max() - df["Price_INR"].min())
)

print(df[["Price_INR", "Price_Normalized"]])

# QUESTION 13:

df["Area_Standardized"] = (
    (df["Area_sqft"] - df["Area_sqft"].mean()) /
    df["Area_sqft"].std()
)

print(df[["Area_sqft", "Area_Standardized"]])

# QUESTION 14:

import matplotlib.pyplot as plt

plt.boxplot(df["Area_sqft"])
plt.title("Boxplot of Property Area")
plt.ylabel("Area in Sqft")
plt.show()

# QUESTION 15:

top_5_cities = (
    df.groupby("City")["Price_INR"]
    .mean()
    .sort_values(ascending=False)
    .head(5)
)

print(top_5_cities)
avg_area_by_type = df.groupby("Property_Type")["Area_sqft"].mean()

print(avg_area_by_type)
city_avg_price = df.groupby("City")["Price_INR"].mean()

city_avg_price.plot(kind="bar")

plt.title("Average Property Price by City")
plt.xlabel("City")
plt.ylabel("Average Price (INR)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

1. Delhi has the highest average property price at ₹75,00,000, while Pune has the lowest average property price at ₹35,00,000. This indicates a significant variation in property prices across different cities.

2. Villas have the highest average area of 1,500 sq. ft., compared to Apartments (1,166.67 sq. ft.) and Independent Houses (1,100 sq. ft.).
