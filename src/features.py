import pandas as pd
import numpy as np
import os

def calculate_rsi(series, window=14):
    """Calculates the Relative Strength Index (RSI)."""
    delta = series.diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=window).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=window).mean()
    
    rs = gain / loss
    return 100 - (100 / (1 + rs))

def process_data(ticker, input_dir="data/raw", output_dir="data/processed"):
    """
    Loads raw data, cleans it, adds features, and creates targets.
    """
    input_path = os.path.join(input_dir, f"{ticker}_raw.csv")
    
    if not os.path.exists(input_path):
        print(f"❌ File not found: {input_path}")
        return

    print(f"Processing data for {ticker}...")
    
    # Load the data
    df = pd.read_csv(input_path, index_col=0, parse_dates=True)

    # --- FIX START ---
    # Force columns to be numbers. If a cell contains "AAPL", it becomes NaN (empty)
    cols_to_fix = ['Open', 'High', 'Low', 'Close', 'Volume']
    for col in cols_to_fix:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors='coerce')
            
    # Remove the rows that had text (now NaNs)
    df.dropna(inplace=True)
    # --- FIX END ---

    # 1. Feature Engineering
    # Simple Moving Averages
    df['SMA_20'] = df['Close'].rolling(window=20).mean()
    df['SMA_50'] = df['Close'].rolling(window=50).mean()
    
    # RSI
    df['RSI'] = calculate_rsi(df['Close'])
    
    # Daily Returns
    df['Daily_Return'] = df['Close'].pct_change()

    # 2. Target Creation
    df['Target_Next_Close'] = df['Close'].shift(-1)
    df['Target_Signal'] = (df['Target_Next_Close'] > df['Close']).astype(int)

    # Remove rows with NaN values (created by rolling windows)
    df.dropna(inplace=True)

    # Save to processed folder
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, f"{ticker}_processed.csv")
    df.to_csv(output_path)
    
    print(f"✅ Processed data saved to: {output_path}")
    print(f"   New Shape: {df.shape}")

if __name__ == "__main__":
    TICKER = "AAPL"
    process_data(TICKER)