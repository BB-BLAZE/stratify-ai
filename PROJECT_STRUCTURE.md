# AI-Driven Financial Application - Project Structure

## 📁 Recommended Folder Structure

```
fintech-ai-project/
│
├── data/
│   ├── raw/                    # Original, immutable data
│   ├── processed/              # Cleaned, transformed data
│   └── README.md              # Data source documentation
│
├── notebooks/
│   ├── 01_data_exploration.ipynb
│   ├── 02_feature_engineering.ipynb
│   ├── 03_model_training.ipynb
│   └── 04_model_evaluation.ipynb
│
├── src/
│   ├── __init__.py
│   ├── data_preprocessing.py   # Data cleaning and transformation
│   ├── feature_engineering.py  # Feature creation logic
│   ├── models.py              # Model training and evaluation
│   └── utils.py               # Helper functions
│
├── models/
│   ├── classification/         # Saved classification models
│   └── regression/            # Saved regression models
│
├── app/
│   ├── streamlit_app.py       # Main Streamlit dashboard
│   ├── components/            # Reusable UI components
│   └── assets/                # Images, CSS, etc.
│
├── tests/
│   └── test_models.py         # Basic unit tests (optional for now)
│
├── outputs/
│   ├── visualizations/        # Generated plots and charts
│   └── reports/               # Model performance reports
│
├── requirements.txt
├── README.md
├── .gitignore
└── config.py                  # Configuration parameters
```

## 🎯 Key Directories Explained

### `/data`
- **raw/**: Keep original datasets here (never modify)
- **processed/**: Store cleaned, feature-engineered data ready for modeling

### `/notebooks`
- Use for exploration and experimentation
- Number them to show workflow progression

### `/src`
- Production-ready Python modules
- Import these in your Streamlit app and notebooks

### `/app`
- All Streamlit UI code
- Keep it separate from ML logic for cleaner code

### `/models`
- Save trained models as `.pkl` or `.joblib` files
- Separate by model type for organization

## 🚀 Setup Instructions

1. **Create the project folder:**
   ```bash
   mkdir fintech-ai-project
   cd fintech-ai-project
   ```

2. **Create all subdirectories:**
   ```bash
   mkdir -p data/{raw,processed} notebooks src models/{classification,regression} app/{components,assets} tests outputs/{visualizations,reports}
   ```

3. **Create empty __init__.py files:**
   ```bash
   touch src/__init__.py
   ```

4. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

5. **Open in VS Code:**
   ```bash
   code .
   ```

## 📊 Dataset Recommendations

### **Option 1: Synthetic Investor Dataset (Kaggle)**
- **Dataset**: "Financial Risk Prediction Dataset" or "Customer Investment Behavior"
- **Search Terms**: "retail investor dataset", "investment prediction dataset", "financial customer segmentation"

### **Option 2: Create Your Own Synthetic Data**
I can help you generate a synthetic dataset with:
- **Features**: Age, Income, Investment Amount, Risk Tolerance, Portfolio Value, Transaction History
- **Classification Target**: Risk Profile (Conservative/Moderate/Aggressive)
- **Regression Target**: Next Month Investment Amount

### **Option 3: Recommended Kaggle Datasets**

1. **"Stock Market Dataset"** - Can be engineered for investor behavior
2. **"Credit Card Dataset"** - Adapt for investment patterns
3. **"Loan Prediction Dataset"** - Similar financial behavior patterns

**How to Find:**
- Go to Kaggle.com
- Search: "investment prediction" or "financial customer behavior"
- Filter by: CSV format, >1000 rows, Financial domain

## 💡 Pro Tips for Your 1-Week Timeline

### Day 1-2: Setup + Data
- Set up this structure
- Download/create dataset
- Basic EDA in notebooks

### Day 3-4: Model Building
- Train classification model (Risk Profile)
- Train regression model (Investment Amount)
- Save models in `/models`

### Day 5-6: Streamlit App
- Build dashboard
- Integrate models
- Add visualizations

### Day 7: Polish + Documentation
- README with screenshots
- Clean up code
- Prepare presentation

## 🔧 VS Code Extensions to Install

1. **Python** (Microsoft)
2. **Jupyter** (Microsoft)
3. **Pylance** (Microsoft)
4. **autopep8** (Code formatting)
5. **GitLens** (Git management)

## 📝 Next Steps

After setting up:
1. Create `config.py` with model parameters
2. Run the dummy script to test environment
3. Start with data exploration notebook
4. Build incrementally - one component at a time!
