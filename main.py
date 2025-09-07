import pandas as pd
import glob
import os

# --- Step 1: Find all the CSV files ---
# Adjust this to the path where your CSV files are stored
data_path = 'C:/Users/Sai Prashanth/OneDrive/Desktop/git_demo/PremierLeaguePredictor/data' 
all_files = glob.glob(os.path.join(data_path, "*.csv"))

# --- Step 2: Load and combine the files ---
all_seasons_df = []
for file in all_files:
    try:
        # Read each CSV file into a DataFrame
        season_df = pd.read_csv(file, encoding='latin1') 
        # Extract season name from filename (e.g., '2023-2024')
        season_df['season'] = os.path.basename(file).split('.')[0]
        all_seasons_df.append(season_df)
    except Exception as e:
        print(f"Error reading {file}: {e}")

# Concatenate all DataFrames into one
# ignore_index=True creates a new clean index for the combined DataFrame
df = pd.concat(all_seasons_df, ignore_index=True)


# --- Step 3: Verify the result ---
print("Data loaded and combined successfully!")
print(f"Shape of the combined DataFrame: {df.shape}") # (rows, columns)

print("\nLast 5 rows of the dataset:")
print(df.head())

print("\nSeasons loaded:")
print(df['season'].value_counts())