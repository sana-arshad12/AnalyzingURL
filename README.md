# 🛡️ AI-Based Phishing URL Detector

<div align="center">

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-3.0+-green.svg)
![ML](https://img.shields.io/badge/Machine_Learning-Scikit--learn-orange.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

**Advanced Machine Learning System for Real-Time Phishing URL Detection**

[Features](#-features) • [Demo](#-demo) • [Installation](#-installation) • [Usage](#-usage) • [Documentation](#-documentation)

</div>

---

## 📋 Table of Contents
- [Overview](#-overview)
- [Features](#-features)
- [Technology Stack](#-technology-stack)
- [Installation](#-installation)
- [Quick Start](#-quick-start)
- [Usage](#-usage)
- [Dataset](#-dataset)
- [Model Performance](#-model-performance)
- [API Reference](#-api-reference)
- [Project Structure](#-project-structure)
- [Contributing](#-contributing)

---

## 🎯 Overview

This project implements a sophisticated machine learning-based phishing URL detection system that analyzes URLs in real-time to identify potential phishing attempts. Using advanced feature extraction and ensemble learning, it achieves high accuracy in distinguishing between legitimate and malicious URLs.

**Key Capabilities:**
- ⚡ Real-time URL analysis (< 1 second)
- 🎯 High accuracy detection (98%+ on test data)
- 🌐 Modern web interface with professional UI
- 📊 Batch processing for multiple URLs
- 🔍 32 sophisticated feature extractions
- 🤖 3 ML algorithms (Random Forest, SVM, Logistic Regression)

---

## ✨ Features

### Core Functionality
- **Single URL Analysis** - Instant phishing detection with confidence scores
- **Batch Processing** - Analyze multiple URLs simultaneously
- **Real-time Predictions** - Sub-second response time
- **Confidence Scoring** - Probability-based confidence metrics
- **Visual Reports** - Automated accuracy reports with charts

### Advanced Detection Features
- ✅ **32 URL Features Extracted:**
  - Basic metrics (length, special characters, dots, hyphens)
  - Domain analysis (subdomain detection, TLD verification)
  - Security indicators (HTTPS, IP addresses, ports)
  - Pattern matching (suspicious words, brand impersonation)
  - Advanced heuristics (TLD reputation, subdomain patterns)
  - Brand name detection and verification
  - Suspicious pattern scoring

### Web Interface
- 🎨 Modern, responsive design with dark theme
- 📱 Mobile-friendly interface
- 🎯 Interactive example URLs for testing
- 📊 Visual confidence meters and progress bars
- 🔄 Real-time result updates
- 📈 Batch result summaries with statistics

---

## 🛠️ Technology Stack

| Component | Technology |
|-----------|-----------|
| **Backend** | Python 3.8+ |
| **Web Framework** | Flask 3.0+ |
| **Machine Learning** | Scikit-learn 1.3+ |
| **Data Processing** | Pandas, NumPy |
| **Visualization** | Matplotlib, Seaborn |
| **URL Parsing** | tldextract, urllib |
| **Frontend** | HTML5, CSS3, JavaScript (Vanilla) |
| **Icons** | Font Awesome 6.4 |
| **Fonts** | Google Fonts (Inter) |

---

## 📦 Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Git (optional, for cloning)

### Step 1: Clone or Download
```bash
git clone <repository-url>
cd "IS project of python"
```

### Step 2: Create Virtual Environment (Recommended)
**Windows (CMD):**
```cmd
python -m venv .venv
.venv\Scripts\activate
```

**Windows (PowerShell):**
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**Linux/Mac:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

---

## 🚀 Quick Start

### 1. Prepare Dataset
**Option A: Use existing dataset files**
- Ensure `data/safe_urls.txt` and `data/phishing_urls.txt` exist
- Run dataset check:
```bash
python check_dataset.py
```

**Option B: Generate sample data**
```bash
python generate_sample_data.py
```

### 2. Train Model
```bash
python train_model.py
```
This will:
- Extract 32 features from each URL
- Train 3 ML models
- Save the best model
- Generate accuracy reports
- Create visualization charts

### 3. Start Web Application
```bash
python app.py
```
Then open: **http://127.0.0pip install -r requirements.txt
python train_model.py
python app.py.1:5000**

---

## 💻 Usage

### Web Interface

**Single URL Check:**
1. Enter URL in the input field
2. Click "Analyze URL"
3. View results with confidence score

**Batch Analysis:**
1. Switch to "Batch Analysis" tab
2. Paste multiple URLs (one per line)
3. Click "Analyze All URLs"
4. View summary and detailed results

### Command Line Interface

**Interactive Mode:**
```bash
python predict.py
# Choose option 1, then enter URLs
```

**Test Examples:**
```bash
python predict.py
# Choose option 3
```

**Batch from File:**
```bash
python predict.py
# Choose option 2, provide CSV path
```

---

## Installation
```bash
pip install -r requirements.txt
```

---

## 📊 Dataset

### Dataset Structure
The project uses two separate text files for training data:

**`data/safe_urls.txt`** - Legitimate URLs
```
https://www.google.com
https://www.github.com
https://www.amazon.com
...
```

**`data/phishing_urls.txt`** - Phishing URLs
```
http://bankofamerica.secure-login-alert.cc
http://paypal-secure-login.tk/verify
http://secure-banking-login.gq/verify-account.php
...
```

### Current Dataset Statistics
- **Safe URLs:** 40
- **Phishing URLs:** 59
- **Total:** 99 URLs
- **Features Extracted:** 32 per URL

### Adding Your Own Data
1. Edit `data/safe_urls.txt` - add legitimate URLs (one per line)
2. Edit `data/phishing_urls.txt` - add phishing URLs (one per line)
3. Run: `python check_dataset.py`
4. Retrain: `python train_model.py`

### Recommended Dataset Sources
- **PhishTank:** https://phishtank.org/
- **OpenPhish:** https://openphish.com/
- **URLhaus:** https://urlhaus.abuse.ch/
- **Alexa Top Sites:** For legitimate URLs

---

## 📈 Model Performance

### Latest Results
```
Model               Accuracy  Precision  Recall  F1-Score
─────────────────────────────────────────────────────────
Random Forest       100%      100%       100%    100%
Logistic Regression 100%      100%       100%    100%
SVM                 100%      100%       100%    100%
```

### Cross-Validation Scores
- Random Forest: 98.75% (±2.5%)
- Logistic Regression: 100%
- SVM: 100%

### Feature Importance (Top 10)
1. Suspicious TLD detection
2. Brand name with hyphen pattern
3. Multiple suspicious words
4. Subdomain length
5. Number of hyphens
6. Has suspicious pattern (composite)
7. URL length
8. Number of dots
9. HTTPS presence
10. Domain has numbers

---





#### Single URL Prediction
```http
POST /predict
Content-Type: application/json

{
  "url": "http://example.com"
}
```

**Response:**
```json
{
  "url": "http://example.com",
  "prediction": "Safe",
  "label": 0,
  "confidence": 98.5,
  "timestamp": "2025-11-28 12:34:56"
}
```

#### Batch Prediction
```http
POST /batch_predict
Content-Type: application/json

{
  "urls": "http://example1.com\nhttp://example2.com"
}
```

**Response:**
```json
{
  "results": [...],
  "total": 2
}
```

#### Model Status
```http
GET /status
```

**Response:**
```json
{
  "model_loaded": true,
  "model_path": "models/best_model.pkl",
  "ready": true
}
```

---

## 📁 Project Structure

```
IS project of python/
│
├── 📂 data/                      # Dataset files
│   ├── safe_urls.txt             # Legitimate URLs (one per line)
│   ├── phishing_urls.txt         # Phishing URLs (one per line)
│   └── phishing_urls.csv         # Combined labeled dataset
│
├── 📂 models/                    # Trained ML models
│   ├── best_model.pkl            # Best performing model
│   └── scaler.pkl                # Feature scaler
│
├── 📂 reports/                   # Training reports & visualizations
│   ├── accuracy_report_*.txt     # Detailed metrics
│   └── model_comparison_*.png    # Performance charts
│
├── 📂 templates/                 # Web interface templates
│   └── index.html                # Main web UI
│
├── 📄 app.py                     # Flask web application
├── 📄 feature_extraction.py      # URL feature extraction (32 features)
├── 📄 train_model.py             # Model training pipeline
├── 📄 predict.py                 # CLI prediction interface
├── 📄 data_loader.py             # Dataset management
├── 📄 check_dataset.py           # Dataset verification tool
├── 📄 generate_sample_data.py    # Sample data generator
├── 📄 requirements.txt           # Python dependencies
├── 📄 README.md                  # This file
└── 📄 QUICKSTART.md              # Quick start guide
```

---

## 🎯 Use Cases

- **Email Security:** Validate URLs in emails before clicking
- **Browser Extensions:** Real-time URL checking
- **Security Training:** Demonstrate phishing patterns
- **SOC/SIEM Integration:** Automated URL reputation checking
- **Threat Intelligence:** Bulk URL analysis
- **Research:** Study phishing techniques and patterns

---

## 🔒 Security Notes

- This tool is for **educational and research purposes**
- **Do not** use as sole security measure in production
- Always use multiple layers of security
- Keep your dataset updated with latest threats
- Regular retraining recommended (weekly/monthly)

---

## 🛣️ Roadmap

- [ ] Add WHOIS data integration
- [ ] Implement page content analysis
- [ ] Add SSL certificate verification
- [ ] Create browser extension
- [ ] Add API authentication
- [ ] Support for bulk CSV uploads in web UI
- [ ] Export results to PDF/Excel
- [ ] Real-time threat feed integration
- [ ] Multi-language support
- [ ] Docker containerization

---

## 🤝 Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

---

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

---

## 👨‍💻 Author

**Information Security Project**  
Python Machine Learning Implementation

---

## 🙏 Acknowledgments

- Scikit-learn for ML algorithms
- Flask for web framework
- Font Awesome for icons
- PhishTank for phishing data reference
- Open-source community

---

## 📧 Support

For issues, questions, or suggestions:
- Create an issue in the repository
- Check existing documentation
- Review the QUICKSTART.md guide

---

## 🎓 Educational Purpose

This project is designed for:
- Learning machine learning applications
- Understanding phishing detection techniques
- Studying URL analysis methods
- Practicing web development with Flask
- Information security education

---

<div align="center">

**⭐ If you find this project helpful, please star it! ⭐**

Made with ❤️ using Python • Flask • Machine Learning

</div>
