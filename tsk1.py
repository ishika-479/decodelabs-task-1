# =====================================================
# STEP 1: IMPORT LIBRARIES
# =====================================================

import pandas as pd
import numpy as np


# =====================================================
# STEP 2: LOAD DATASET
# =====================================================

df = pd.read_csv("raw_messy_data_extended.csv")

print("Dataset Loaded Successfully")
print(df.head())


# =====================================================
# STEP 3: CHECK DATASET INFORMATION
# =====================================================

print("\nDataset Shape:")
print(df.shape)

print("\nDataset Info:")
print(df.info())


# =====================================================
# STEP 4: CHECK MISSING VALUES
# =====================================================

print("\nMissing Values:")
print(df.isnull().sum())


# =====================================================
# STEP 5: CHECK DUPLICATE RECORDS
# =====================================================

print("\nDuplicate Rows:")
print(df.duplicated().sum())

print("\nDuplicate Order IDs:")
print(df['Order_ID'].duplicated().sum())


# =====================================================
# STEP 6: HANDLE MISSING VALUES
# =====================================================

# Customer Name
df['Customer_Name'] = df['Customer_Name'].fillna('Unknown')

# Age
df['Age'] = df['Age'].fillna(df['Age'].median())

# Price
df['Price'] = df['Price'].fillna(df['Price'].median())

# Quantity
df['Quantity'] = df['Quantity'].fillna(df['Quantity'].median())


# =====================================================
# STEP 7: REMOVE DUPLICATES
# =====================================================

df = df.drop_duplicates(subset=['Order_ID'])

print("\nDuplicates Removed Successfully")


# =====================================================
# STEP 8: STANDARDIZE CUSTOMER NAMES
# =====================================================

df['Customer_Name'] = (
    df['Customer_Name']
    .astype(str)
    .str.strip()
    .str.title()
)


# =====================================================
# STEP 9: STANDARDIZE CITY NAMES
# =====================================================

city_mapping = {
    'BLR': 'Bengaluru',
    'MUMBAI': 'Mumbai',
    'mumbai': 'Mumbai',
    'CHENNAI': 'Chennai',
    'delhi': 'Delhi',
    'pune': 'Pune'
}

df['City'] = df['City'].replace(city_mapping)
df['City'] = df['City'].str.title().str.strip()


# =====================================================
# STEP 10: STANDARDIZE STATUS COLUMN
# =====================================================

df['Status'] = (
    df['Status']
    .astype(str)
    .str.strip()
    .str.title()
)


# =====================================================
# STEP 11: CONVERT DATE FORMAT
# =====================================================

df['Order_Date'] = pd.to_datetime(
    df['Order_Date'],
    errors='coerce'
)

df['Order_Date'] = df['Order_Date'].dt.strftime('%Y-%m-%d')


# =====================================================
# STEP 12: FORMAT NUMERIC COLUMNS
# =====================================================

df['Price'] = df['Price'].round(2)
df['Age'] = df['Age'].astype(int)
df['Quantity'] = df['Quantity'].astype(int)


# =====================================================
# STEP 13: VERIFY CLEANING
# =====================================================

print("\nRemaining Missing Values:")
print(df.isnull().sum())

print("\nRemaining Duplicate Order IDs:")
print(df['Order_ID'].duplicated().sum())

print("\nSample Dates:")
print(df['Order_Date'].head())


# =====================================================
# STEP 14: CREATE CHANGE LOG
# =====================================================

change_log = pd.DataFrame({
    'Change_ID': ['CR001', 'CR002', 'CR003', 'CR004', 'CR005', 'CR006'],
    'Description': [
        'Filled missing Customer Names',
        'Filled missing Age values using Median',
        'Filled missing Price values using Median',
        'Filled missing Quantity values using Median',
        'Removed Duplicate Order IDs',
        'Standardized Date, City and Status formats'
    ]
})

change_log.to_csv('change_log.csv', index=False)


# =====================================================
# STEP 15: SAVE CLEANED DATASET
# =====================================================

df.to_csv('cleaned_dataset.csv', index=False)

print("\n===================================")
print("DATA CLEANING COMPLETED SUCCESSFULLY")
print("Files Generated:")
print("1. cleaned_dataset.csv")
print("2. change_log.csv")
print("===================================")