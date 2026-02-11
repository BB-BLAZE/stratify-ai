import os
import yfinance as yf # type: ignore
import pandas as pd
from datetime import datetime

def fetch_stock_data(ticker, start_date, end_date, output_dir="data/raw"):
    """
    Fetches historical stock data from Yahoo Finance and saves it to a CSV file.

    Args:
        ticker (str): The stock ticker symbol (e.g., 'AAPL', 'GOOGL', 'MSFT').
        start_date (str): Start date in 'YYYY-MM-DD' format.
        end_date (str): End date in 'YYYY-MM-DD' format.
        output_dir (str): Directory to save the raw data.
    """
    print(f"Downloading data for {ticker} from {start_date} to {end_date}...")

    try:
        # Download data
        df = yf.download(ticker, start=start_date, end=end_date)

        if df.empty:
            print(f"No data found for {ticker}. Please check the ticker symbol.")
            return None

        # Ensure the output directory exists
        os.makedirs(output_dir, exist_ok=True)

        # Save to CSV
        file_path = os.path.join(output_dir, f"{ticker}_raw.csv")
        df.to_csv(file_path)
        
        print(f"✅ Data saved successfully to: {file_path}")
        print(f"   Shape: {df.shape}")
        return file_path

    except Exception as e:
        print(f"❌ Error fetching data: {e}")
        return None

if __name__ == "__main__":
    # Example usage: Fetch Apple stock data for the last 2 years
    # You can change 'AAPL' to any ticker relevant to your project context
    
    TICKER = "AAPL" 
    START_DATE = "2022-01-01"
    END_DATE = datetime.today().strftime('%Y-%m-%d') # Today's date

    # This assumes you are running the script from the root 'fintech-ai-project' folder
    fetch_stock_data(TICKER, START_DATE, END_DATE)