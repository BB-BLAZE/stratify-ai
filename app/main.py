import streamlit as st
import pandas as pd
import joblib
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import os
import sys
from datetime import datetime

# --- MAGIC: Allow importing from the 'src' folder ---
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.data_loader import fetch_stock_data
from src.features import process_data
from src.train_models import train_models

# Set page config
st.set_page_config(page_title="Stratify.ai", layout="wide")

# Custom CSS
st.markdown("""
    <style>
    .metric-card {
        background-color: #0e1117;
        border: 1px solid #262730;
        padding: 20px;
        border-radius: 10px;
        color: white;
    }
    </style>
    """, unsafe_allow_html=True)

# Title
st.title("⚡ Stratify.ai")
st.markdown("### AI-Powered Financial Insights for Retail Investors")

# --- SIDEBAR ---
st.sidebar.header("User Input")
ticker = st.sidebar.text_input("Enter Stock Ticker", value="AAPL").upper()
analyze_btn = st.sidebar.button("Analyze Stock")

st.sidebar.markdown("---")
st.sidebar.info("This tool uses Random Forest models to analyze price trends (SMA) and momentum (RSI).")

# --- HELPER FUNCTIONS ---
def run_pipeline(ticker):
    with st.spinner(f"Downloading data for {ticker}..."):
        start_date = "2022-01-01"
        end_date = datetime.today().strftime('%Y-%m-%d')
        data_path = fetch_stock_data(ticker, start_date, end_date)
        if not data_path: return False

    with st.spinner(f"Calculating technical indicators for {ticker}..."):
        process_data(ticker)

    with st.spinner(f"Training AI models for {ticker}... (This may take a moment)"):
        train_models(ticker)
        
    return True

# --- MAIN LOGIC ---
model_path = f"models/regression/{ticker}_regressor.joblib"
data_path = f"data/processed/{ticker}_processed.csv"

if analyze_btn or not os.path.exists(model_path):
    if analyze_btn:
        if run_pipeline(ticker):
            st.success(f"Successfully analyzed {ticker}!")
        else:
            st.error(f"Could not find data for ticker '{ticker}'.")
            st.stop()
    elif not os.path.exists(model_path):
        st.info(f"Models for {ticker} not found. Click 'Analyze Stock' to build them.")
        st.stop()

if os.path.exists(data_path) and os.path.exists(model_path):
    
    # Load Data & Models
    df = pd.read_csv(data_path, index_col=0, parse_dates=True)
    latest_data = df.iloc[[-1]]
    reg_model = joblib.load(f"models/regression/{ticker}_regressor.joblib")
    class_model = joblib.load(f"models/classification/{ticker}_classifier.joblib")

    # Create Tabs
    tab1, tab2 = st.tabs(["📈 Dashboard", "💰 Backtest Performance"])

    # --- TAB 1: DASHBOARD ---
    with tab1:
        # Predictions
        col1, col2, col3 = st.columns(3)
        features = ['SMA_20', 'SMA_50', 'RSI', 'Daily_Return']
        current_features = latest_data[features]
        
        predicted_price = reg_model.predict(current_features)[0]
        current_price = latest_data['Close'].values[0]
        signal = class_model.predict(current_features)[0]
        
        with col1: st.metric("Current Price", f"${current_price:.2f}")
        with col2: st.metric("AI Predicted Price", f"${predicted_price:.2f}", f"{predicted_price - current_price:.2f}")
        with col3: 
            if signal == 1: st.success("Strategy: BUY 🟢")
            else: st.error("Strategy: SELL/WAIT 🔴")

        # Advanced Chart
        st.subheader(f"📊 Technical Analysis: {ticker}")
        fig = make_subplots(rows=2, cols=1, shared_xaxes=True, vertical_spacing=0.03, row_heights=[0.7, 0.3])
        fig.add_trace(go.Candlestick(x=df.index, open=df['Open'], high=df['High'], low=df['Low'], close=df['Close'], name='Price'), row=1, col=1)
        fig.add_trace(go.Scatter(x=df.index, y=df['SMA_20'], line=dict(color='orange', width=1), name='SMA 20'), row=1, col=1)
        fig.add_trace(go.Scatter(x=df.index, y=df['SMA_50'], line=dict(color='blue', width=1), name='SMA 50'), row=1, col=1)
        fig.add_trace(go.Scatter(x=df.index, y=df['RSI'], line=dict(color='purple', width=2), name='RSI'), row=2, col=1)
        fig.add_hline(y=70, line_dash="dash", line_color="red", row=2, col=1)
        fig.add_hline(y=30, line_dash="dash", line_color="green", row=2, col=1)
        fig.update_layout(height=500, xaxis_rangeslider_visible=False, template="plotly_dark")
        st.plotly_chart(fig, use_container_width=True)

    # --- TAB 2: BACKTESTING (The Proof) ---
    with tab2:
        st.header("Simulation Results (Past 1 Year)")
        
        # 1. Run the AI on ALL historical data
        X_all = df[features]
        df['AI_Signal'] = class_model.predict(X_all)
        
        # 2. Calculate Returns
        # Strategy Return = Market Return * Yesterday's AI Signal
        # (If AI said "Buy" yesterday, we earn today's return. If "Sell", we earn 0)
        df['Strategy_Return'] = df['Daily_Return'] * df['AI_Signal'].shift(1)
        
        # Cumulative Returns (Growth of $1)
        df['Cumulative_Market'] = (1 + df['Daily_Return']).cumprod()
        df['Cumulative_Strategy'] = (1 + df['Strategy_Return']).cumprod()
        
        # Metrics
        total_market_return = df['Cumulative_Market'].iloc[-1] - 1
        total_strategy_return = df['Cumulative_Strategy'].iloc[-1] - 1
        
        m1, m2 = st.columns(2)
        m1.metric("Buy & Hold Return", f"{total_market_return:.2%}")
        m2.metric("AI Strategy Return", f"{total_strategy_return:.2%}", delta=f"{(total_strategy_return - total_market_return):.2%}")

        # Plot Performance
        st.subheader("Portfolio Growth: AI vs. Market")
        fig_backtest = go.Figure()
        fig_backtest.add_trace(go.Scatter(x=df.index, y=df['Cumulative_Market'], name='Buy & Hold', line=dict(color='gray', dash='dash')))
        fig_backtest.add_trace(go.Scatter(x=df.index, y=df['Cumulative_Strategy'], name='AI Strategy', line=dict(color='green', width=2)))
        fig_backtest.update_layout(height=400, template="plotly_dark", yaxis_title="Growth of $1")
        st.plotly_chart(fig_backtest, use_container_width=True)
        
        st.info("Note: This is a simplified backtest ignoring transaction fees.")