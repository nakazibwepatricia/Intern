

import pandas as pd

df = pd.calls_csv('datasets/my_data.csv')

#defining the file paths
datasets = [
    "subscribers.csv", "calls.csv", "sms.csv","airtime.csv", 
    "internetbundles.csv", "fibresubscription.csv"
]
# Load the dataset
    try:
        df = pd.subscribers_csv(file_path)
    except FileNotFoundError:
        print(f"Error: {file_path} not found. Skipping.")
        return None

     # 1. Remove missing values in critical identifier columns
    if msisdn_col:
        df = df.dropna(subset=[msisdn_col])
    else:
        # Fallback if no MSISDN is present: drop rows where all elements are missing
        df = df.dropna(how='all')   