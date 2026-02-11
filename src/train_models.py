import pandas as pd
import joblib
import os
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor, RandomForestClassifier
from sklearn.metrics import mean_squared_error, accuracy_score

def train_models(ticker):
    """
    Trains a Regression model (Price) and Classification model (Buy/Sell).
    Saves them to the 'models/' directory.
    """
    # 1. Load the processed data
    data_path = f"data/processed/{ticker}_processed.csv"
    if not os.path.exists(data_path):
        print(f"❌ Data not found at {data_path}. Run features.py first.")
        return

    print(f"Training models for {ticker}...")
    df = pd.read_csv(data_path, index_col=0)

    # 2. Define Features (Inputs) and Targets (Outputs)
    # The AI learns from these technical indicators:
    features = ['SMA_20', 'SMA_50', 'RSI', 'Daily_Return']
    
    X = df[features]
    y_price = df['Target_Next_Close']  # Target for Regression
    y_signal = df['Target_Signal']     # Target for Classification

    # 3. Split into Training and Testing sets (80% train, 20% test)
    # We use 'random_state=42' to get the same results every time
    X_train, X_test, y_price_train, y_price_test, y_signal_train, y_signal_test = train_test_split(
        X, y_price, y_signal, test_size=0.2, shuffle=False
    )

    # --- MODEL 1: REGRESSION (Predicting Price) ---
    print("\n🤖 Training Price Predictor (Regression)...")
    reg_model = RandomForestRegressor(n_estimators=100, random_state=42)
    reg_model.fit(X_train, y_price_train)
    
    # Evaluate
    predictions = reg_model.predict(X_test)
    mse = mean_squared_error(y_price_test, predictions)
    print(f"   ✅ Model Trained. RMSE (Error): {mse**0.5:.2f}")

    # Save Model
    os.makedirs("models/regression", exist_ok=True)
    joblib.dump(reg_model, f"models/regression/{ticker}_regressor.joblib")


    # --- MODEL 2: CLASSIFICATION (Predicting Buy/Sell Signal) ---
    print("\n🧠 Training Strategy Advisor (Classification)...")
    class_model = RandomForestClassifier(n_estimators=100, random_state=42)
    class_model.fit(X_train, y_signal_train)
    
    # Evaluate
    accuracy = class_model.score(X_test, y_signal_test)
    print(f"   ✅ Model Trained. Accuracy: {accuracy*100:.2f}%")

    # Save Model
    os.makedirs("models/classification", exist_ok=True)
    joblib.dump(class_model, f"models/classification/{ticker}_classifier.joblib")
    
    print("\n🎉 All models saved successfully!")

if __name__ == "__main__":
    TICKER = "AAPL"
    train_models(TICKER)