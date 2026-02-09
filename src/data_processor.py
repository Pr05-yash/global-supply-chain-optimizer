import pandas as pd

def clean_supply_chain_data(file_path):
    # Loading dataset with encoding for MNC-scale data
    df = pd.read_csv(file_path, encoding='ISO-8859-1')

    # Selecting columns important for MNC Logistics
    cols = ['Order Region', 'Sales', 'Order Item Quantity', 'days for shipping (real)', 'Delivery Status',]
    df = df[cols]

    # Cleaning column names for better coding
    df.columns = [c.lower().replace(' ', '_') for c in df.columns]
    return df