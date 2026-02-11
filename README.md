# ⚡ Stratify.ai

### AI-Powered Financial Insights for Retail Investors

Stratify.ai is a comprehensive Machine Learning application designed to bridge the gap between raw market data and actionable investment strategies. It leverages historical stock data and technical indicators to provide predictive insights.

![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-App-ff4b4b)
![Scikit-Learn](https://img.shields.io/badge/ML-Scikit--Learn-orange)

## 🚀 Features

* **Real-Time Data:** Fetches live historical data for any stock ticker (AAPL, TSLA, BTC-USD, etc.) using `yfinance`.
* **Predictive Modeling:** Uses **Random Forest Regressors** to predict next-day closing prices.
* **Strategy Engine:** A Classification model generates **BUY** or **SELL** signals based on market momentum.
* **Interactive Dashboard:** A professional UI built with Streamlit and Plotly for deep technical analysis (RSI, SMA).
* **Backtesting Simulator:** Simulates the AI's performance over the last year vs. a "Buy & Hold" strategy.

## 🛠️ Installation & Setup

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/BB-BLAZE/stratify-ai.git](https://github.com/BB-BLAZE/stratify-ai.git)
    cd stratify-ai
    ```

2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Run the App:**
    ```bash
    streamlit run app/main.py
    ```

## 🧠 How It Works

1.  **Data Loader:** Downloads raw financial data.
2.  **Feature Engineering:** Calculates SMA-20, SMA-50, RSI, and Volatility.
3.  **Model Training:** Trains two Random Forest models (Regressor for Price, Classifier for Signal) on 80% of the data.
4.  **Inference:** The app runs the models on the latest data to provide real-time insights.

---
*Disclaimer: This tool is for educational purposes only. Always conduct your own research before investing.*