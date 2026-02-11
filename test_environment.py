"""
test_environment.py
-------------------
Quick test script to verify your ML environment is set up correctly.
This creates dummy data and trains a simple Linear Regression model.

Run this with: python test_environment.py
"""

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
import matplotlib.pyplot as plt
import seaborn as sns

print("=" * 60)
print("🚀 TESTING YOUR ML ENVIRONMENT")
print("=" * 60)

# Step 1: Generate Dummy Investment Data
print("\n📊 Step 1: Generating dummy investment data...")

np.random.seed(42)
n_samples = 200

# Features: Age, Income, Investment Experience
age = np.random.randint(22, 65, n_samples)
annual_income = np.random.randint(30000, 150000, n_samples)
investment_experience = np.random.randint(0, 20, n_samples)

# Target: Monthly Investment Amount (influenced by income and age)
# Formula: Investment = 0.05 * Income + 10 * Age + noise
monthly_investment = (
    0.05 * annual_income + 
    10 * age + 
    5 * investment_experience + 
    np.random.normal(0, 500, n_samples)  # Add some noise
)

# Create DataFrame
data = pd.DataFrame({
    'age': age,
    'annual_income': annual_income,
    'investment_experience': investment_experience,
    'monthly_investment': monthly_investment
})

print(f"✅ Created dataset with {n_samples} samples and {len(data.columns)} features")
print("\nFirst 5 rows:")
print(data.head())
print("\nDataset Statistics:")
print(data.describe())

# Step 2: Prepare Data for Training
print("\n🔧 Step 2: Preparing data for training...")

X = data[['age', 'annual_income', 'investment_experience']]
y = data['monthly_investment']

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print(f"✅ Training set: {len(X_train)} samples")
print(f"✅ Test set: {len(X_test)} samples")

# Step 3: Train Linear Regression Model
print("\n🤖 Step 3: Training Linear Regression model...")

model = LinearRegression()
model.fit(X_train, y_train)

print("✅ Model trained successfully!")
print(f"\nModel Coefficients:")
print(f"  - Age: {model.coef_[0]:.2f}")
print(f"  - Annual Income: {model.coef_[1]:.5f}")
print(f"  - Investment Experience: {model.coef_[2]:.2f}")
print(f"  - Intercept: {model.intercept_:.2f}")

# Step 4: Make Predictions and Evaluate
print("\n📈 Step 4: Evaluating model performance...")

y_pred = model.predict(X_test)

mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)
r2 = r2_score(y_test, y_pred)

print(f"✅ Mean Squared Error: {mse:.2f}")
print(f"✅ Root Mean Squared Error: {rmse:.2f}")
print(f"✅ R² Score: {r2:.4f}")

if r2 > 0.8:
    print("🎉 Excellent model performance! (R² > 0.8)")
elif r2 > 0.6:
    print("👍 Good model performance! (R² > 0.6)")
else:
    print("⚠️  Model needs improvement (R² < 0.6)")

# Step 5: Visualize Results
print("\n📊 Step 5: Creating visualization...")

plt.figure(figsize=(10, 6))

# Actual vs Predicted scatter plot
plt.scatter(y_test, y_pred, alpha=0.6, edgecolors='k', s=80)
plt.plot([y_test.min(), y_test.max()], 
         [y_test.min(), y_test.max()], 
         'r--', lw=2, label='Perfect Prediction')

plt.xlabel('Actual Monthly Investment ($)', fontsize=12)
plt.ylabel('Predicted Monthly Investment ($)', fontsize=12)
plt.title('Linear Regression: Actual vs Predicted Investment Amounts', 
          fontsize=14, fontweight='bold')
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()

# Save the plot
output_path = 'outputs/visualizations/test_regression_results.png'
plt.savefig(output_path, dpi=150, bbox_inches='tight')
print(f"✅ Plot saved to: {output_path}")

plt.show()

# Step 6: Test a Prediction
print("\n🔮 Step 6: Testing prediction on new data...")

# Example: 35-year-old with $80,000 income and 5 years experience
new_investor = pd.DataFrame({
    'age': [35],
    'annual_income': [80000],
    'investment_experience': [5]
})

predicted_investment = model.predict(new_investor)[0]

print(f"\n📋 New Investor Profile:")
print(f"  - Age: 35 years")
print(f"  - Annual Income: $80,000")
print(f"  - Investment Experience: 5 years")
print(f"\n💰 Predicted Monthly Investment: ${predicted_investment:.2f}")

# Final Summary
print("\n" + "=" * 60)
print("✅ ALL TESTS PASSED! YOUR ENVIRONMENT IS READY!")
print("=" * 60)
print("\n📝 Summary:")
print(f"  ✓ Dataset creation: SUCCESS")
print(f"  ✓ Model training: SUCCESS")
print(f"  ✓ Model evaluation: SUCCESS (R² = {r2:.4f})")
print(f"  ✓ Visualization: SUCCESS")
print(f"  ✓ Prediction: SUCCESS")
print("\n🚀 You're all set to build your Fintech AI project!")
print("=" * 60)