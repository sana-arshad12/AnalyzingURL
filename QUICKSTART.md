# Quick Start Guide - Phishing URL Detector

## Step-by-Step Instructions

### Step 1: Install Dependencies
Open terminal and run:
```bash
pip install -r requirements.txt
```

### Step 2: Generate Sample Dataset (or use your own)
If you don't have a dataset, generate a sample one:
```bash
python generate_sample_data.py
```

This creates `data/phishing_urls.csv` with 80 URLs (40 safe, 40 phishing)

**OR** use your own dataset with this format:
- File: `data/phishing_urls.csv`
- Columns: `url`, `label`
- Labels: 0 = safe, 1 = phishing

### Step 3: Train the Model
```bash
python train_model.py
```

This will:
- Extract 26 features from each URL
- Train 3 ML models (Random Forest, Logistic Regression, SVM)
- Generate accuracy report in `reports/` folder
- Save best model to `models/` folder
- Create visualizations

Expected output:
- Trained models with 85-95%+ accuracy (depending on dataset)
- Detailed metrics: precision, recall, F1-score
- Confusion matrix visualization

### Step 4: Make Predictions
```bash
python predict.py
```

Choose from:
1. **Interactive mode** - Enter URLs one by one
2. **Batch mode** - Predict from CSV file
3. **Test mode** - Test with example URLs

## Project Features

### Feature Extraction (26 features):
- URL length and structure
- Number of special characters (dots, hyphens, @, etc.)
- Domain analysis (length, subdomains)
- Security indicators (HTTPS, IP address)
- Suspicious word detection
- Character ratios (digits, letters, special chars)

### Machine Learning Models:
1. **Random Forest** - Ensemble learning (usually best performer)
2. **Logistic Regression** - Fast, interpretable
3. **SVM** - Powerful for complex patterns

### Output:
- **Accuracy Report** (`reports/accuracy_report_*.txt`)
  - Model comparison table
  - Classification metrics
  - Confusion matrix
  
- **Visualizations** (`reports/model_comparison_*.png`)
  - Accuracy comparison chart
  - Precision/Recall/F1 charts
  - Confusion matrix heatmap
  - Cross-validation scores

- **Trained Model** (`models/best_model.pkl`)
  - Ready for deployment
  - Can be integrated into applications

## Example Usage

### Training Output:
```
Loading data...
Loaded 80 URLs
Extracting features...
Training Random Forest... Accuracy: 0.9375
Training Logistic Regression... Accuracy: 0.8750
Training SVM... Accuracy: 0.9062

Best Model: Random Forest
```

### Prediction Example:
```
URL: http://paypal-secure-login.tk/verify
Prediction: Phishing
Confidence: 97.3%
```

## Tips for Better Results

1. **Larger Dataset**: Use 1000+ URLs for better accuracy
2. **Balanced Data**: Equal number of safe and phishing URLs
3. **Real Data**: Use actual phishing URLs from sources like PhishTank
4. **Feature Engineering**: The model extracts 26 features automatically

## Troubleshooting

**Error: Dataset not found**
- Run `python generate_sample_data.py` first
- Or create `data/phishing_urls.csv` manually

**Error: Model not found**
- Run `python train_model.py` before predictions

**Low accuracy**
- Need more training data
- Check if dataset is balanced
- Ensure URLs are valid

## Next Steps

- Collect real phishing URLs from PhishTank.org
- Expand dataset to 10,000+ URLs
- Add more features (WHOIS data, page content, etc.)
- Deploy as web API or browser extension
- Implement real-time URL scanning
