import pandas as pd
import os
import numpy as np

def clean_cic_ids_2017():
    raw_folder = os.path.join('data', 'raw')
    processed_file = os.path.join('data', 'processed', 'combined_ids_data.csv')
    
    # 1. Get all CSV files in the raw folder
    csv_files = [f for f in os.listdir(raw_folder) if f.endswith('.csv')]
    
    if not csv_files:
        print(f"No CSV files found in {raw_folder}")
        return

    all_data = []

    for file in csv_files:
        file_path = os.path.join(raw_folder, file)
        print(f"Processing: {file}...")
        
        # Load the file
        # Using low_memory=False because CIC-IDS2017 has many columns
        df = pd.read_csv(file_path, low_memory=False)

        # 2. Fix Column Names (remove the annoying spaces)
        df.columns = df.columns.str.strip()

        # 3. Handle Infinity and NaN values (CRITICAL for this dataset)
        # Replace 'Infinity' string or actual np.inf with NaN, then drop them
        df.replace([np.inf, -np.inf], np.nan, inplace=True)
        df.dropna(inplace=True)

        all_data.append(df)

    # 4. Merge everything together
    print("Merging all files into one...")
    combined_df = pd.concat(all_data, ignore_index=True)

    # 5. Create the processed folder if missing and save
    os.makedirs(os.path.dirname(processed_file), exist_ok=True)
    combined_df.to_csv(processed_file, index=False)
    
    print(f"--- SUCCESS ---")
    print(f"Total Rows: {len(combined_df)}")
    print(f"Cleaned file saved at: {processed_file}")

if __name__ == "__main__":
    clean_cic_ids_2017()