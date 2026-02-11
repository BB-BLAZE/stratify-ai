# config.py
# Configuration file for the Fintech AI Project

import os
from pathlib import Path

# Project Paths
PROJECT_ROOT = Path(__file__).parent
DATA_DIR = PROJECT_ROOT / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
MODELS_DIR = PROJECT_ROOT / "models"
OUTPUTS_DIR = PROJECT_ROOT / "outputs"

# Create directories if they don't exist
for dir_path in [RAW_DATA_DIR, PROCESSED_DATA_DIR, MODELS_DIR, OUTPUTS_DIR]:
    dir_path.mkdir(parents=True, exist_ok=True)

# Data Settings
RANDOM_STATE = 42
TEST_SIZE = 0.2
VALIDATION_SIZE = 0.1

# Classification Model Settings
CLASSIFICATION_MODELS = {
    'logistic_regression': {
        'max_iter': 1000,
        'random_state': RANDOM_STATE
    },
    'random_forest': {
        'n_estimators': 100,
        'max_depth': 10,
        'random_state': RANDOM_STATE
    },
    'gradient_boosting': {
        'n_estimators': 100,
        'learning_rate': 0.1,
        'random_state': RANDOM_STATE
    }
}

# Regression Model Settings
REGRESSION_MODELS = {
    'linear_regression': {},
    'ridge': {
        'alpha': 1.0,
        'random_state': RANDOM_STATE
    },
    'random_forest': {
        'n_estimators': 100,
        'max_depth': 10,
        'random_state': RANDOM_STATE
    }
}

# Feature Engineering
NUMERIC_FEATURES = [
    'age', 'annual_income', 'monthly_savings', 
    'current_portfolio_value', 'investment_experience_years'
]

CATEGORICAL_FEATURES = [
    'employment_type', 'education_level', 'marital_status'
]

TARGET_CLASSIFICATION = 'risk_profile'  # Low, Medium, High
TARGET_REGRESSION = 'next_month_investment'  # Continuous value

# Streamlit App Settings
APP_TITLE = "AI-Powered Financial Advisor"
APP_ICON = "💰"
PAGE_CONFIG = {
    'page_title': APP_TITLE,
    'page_icon': APP_ICON,
    'layout': 'wide'
}

# Model Performance Thresholds
MIN_ACCURACY = 0.70  # For classification
MIN_R2_SCORE = 0.60  # For regression

# Visualization Settings
PLOT_STYLE = 'seaborn-v0_8-darkgrid'
FIGURE_SIZE = (10, 6)
COLOR_PALETTE = 'husl'

# Risk Profile Labels
RISK_LABELS = {
    0: 'Conservative',
    1: 'Moderate', 
    2: 'Aggressive'
}

# Investment Recommendations
INVESTMENT_RECOMMENDATIONS = {
    'Conservative': {
        'stocks': 20,
        'bonds': 60,
        'cash': 20,
        'description': 'Low-risk portfolio focused on capital preservation'
    },
    'Moderate': {
        'stocks': 50,
        'bonds': 40,
        'cash': 10,
        'description': 'Balanced portfolio with moderate growth potential'
    },
    'Aggressive': {
        'stocks': 80,
        'bonds': 15,
        'cash': 5,
        'description': 'High-growth portfolio with higher risk tolerance'
    }
}

# Logging
LOG_LEVEL = 'INFO'
LOG_FORMAT = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
