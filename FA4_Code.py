import pandas as pd
import os

file_path = r"C:\Users\Emmanuel\Downloads\Taxi_Trips_(2024-)_20251207.csv"
print(f"Reading file from: {file_path}")

try:
    df = pd.read_csv(file_path, nrows=10000, on_bad_lines='skip')
    print("Data Loaded Successfully!")
except FileNotFoundError:
    print("CRITICAL ERROR: File not found. Rename your CSV to 'Taxi_Trips.csv'.")
    exit()


cols_to_fix = ['Fare', 'Tips', 'Trip Total', 'Tolls', 'Extras']
for col in cols_to_fix:
    if col in df.columns:
        df[col] = df[col].astype(str).str.replace(r'[$,]', '', regex=True)
        df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0)


if 'Trip Start Timestamp' in df.columns:
    df['Trip Start Timestamp'] = pd.to_datetime(df['Trip Start Timestamp'])
    df['Month_Name'] = df['Trip Start Timestamp'].dt.month_name()
    df['Day_Name'] = df['Trip Start Timestamp'].dt.day_name()
    df['Hour'] = df['Trip Start Timestamp'].dt.hour

print("-" * 60)


print("\n--- 1. SLICE OPERATION (First 20 Rows) ---")
print("Objective: Analyze trips by 'Flash Cab'.")

if 'Company' in df.columns:
    slice_df = df[df['Company'] == 'Flash Cab']
    if not slice_df.empty:
        # Showing 20 rows now
        print(slice_df[['Trip Start Timestamp', 'Trip Miles', 'Trip Total']].head(20))
    else:
        print("No Flash Cab trips found in this sample.")


print("\n--- 2. DICE OPERATION (First 20 Rows) ---")
print("Objective: Credit Card payments > 5 Miles.")

if 'Payment Type' in df.columns:
    dice_df = df[
        (df['Payment Type'] == 'Credit Card') & 
        (df['Trip Miles'] > 5)
    ]
    if not dice_df.empty:
        print(dice_df[['Payment Type', 'Trip Miles', 'Trip Total']].head(20))
    else:
        print("No trips matched the Dice criteria.")


print("\n--- 3. ROLL-UP OPERATION ---")
print("Objective: Monthly Revenue.")

if 'Month_Name' in df.columns:
    rollup_df = df.groupby('Month_Name')['Trip Total'].sum().reset_index()
    print(rollup_df)


print("\n--- 4. DRILL-DOWN OPERATION ---")
print("Objective: Mobile Payments by Company.")

if 'Payment Type' in df.columns:
    drilldown_df = df[df['Payment Type'] == 'Mobile']
    drilldown_result = drilldown_df.groupby('Company')['Trip Total'].count().sort_values(ascending=False)
    print(drilldown_result.head(20))


print("\n--- 5. PIVOT OPERATION ---")
print("Objective: Average Tips (Company vs Payment Type).")

if 'Tips' in df.columns and 'Company' in df.columns:
    pivot_table = pd.pivot_table(
        df, 
        values='Tips', 
        index='Company', 
        columns='Payment Type', 
        aggfunc='mean',
        fill_value=0
    ).round(2)
    
    print(pivot_table.head(20))