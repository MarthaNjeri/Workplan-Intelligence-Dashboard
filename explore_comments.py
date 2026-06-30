import pandas as pd

# Load the dataframe we just saved
df = pd.read_csv("master_operational_cleaned.csv")

print("📋 --- TOP 20 UNIQUE ENTRIES IN COMMENTS/ACTIONS ---")
# Print value counts of the raw text columns to find the CFO's unique status markers
print(df['RAW_COMMENTS'].value_counts().head(20))

print("\n🤔 Percentage of completely empty comment cells:")
empty_pct = (df['RAW_COMMENTS'].isna().sum() / len(df)) * 100
print(f"{empty_pct:.1f}% of rows have no comments at all.")