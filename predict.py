"""
Prediction Script for Phishing URL Detection
Load trained model and make predictions on new URLs
"""

import pandas as pd
import joblib
import os
from feature_extraction import URLFeatureExtractor


class PhishingPredictor:
    """Make predictions using trained model"""
    
    def __init__(self, model_path='models/best_model.pkl', scaler_path='models/scaler.pkl'):
        """Load trained model and scaler"""
        if not os.path.exists(model_path):
            raise FileNotFoundError(f"Model not found at {model_path}. Please train the model first.")
        
        if not os.path.exists(scaler_path):
            raise FileNotFoundError(f"Scaler not found at {scaler_path}. Please train the model first.")
        
        print("Loading model and scaler...")
        self.model = joblib.load(model_path)
        self.scaler = joblib.load(scaler_path)
        self.feature_extractor = URLFeatureExtractor()
        print("✓ Model loaded successfully\n")
    
    def predict(self, url):
        """Predict if a single URL is phishing or safe"""
        # Extract features
        features = self.feature_extractor.extract_features(url)
        features_df = pd.DataFrame([features])
        
        # Scale features
        features_scaled = self.scaler.transform(features_df)
        
        # Predict
        prediction = self.model.predict(features_scaled)[0]
        
        # Get probability if available
        if hasattr(self.model, 'predict_proba'):
            probability = self.model.predict_proba(features_scaled)[0]
            confidence = probability[prediction]
        else:
            confidence = None
        
        result = {
            'url': url,
            'prediction': 'Phishing' if prediction == 1 else 'Safe',
            'label': int(prediction),
            'confidence': confidence
        }
        
        return result
    
    def predict_batch(self, urls):
        """Predict multiple URLs"""
        results = []
        for url in urls:
            result = self.predict(url)
            results.append(result)
        return results
    
    def predict_from_file(self, filepath):
        """Predict URLs from a CSV file"""
        df = pd.read_csv(filepath)
        if 'url' not in df.columns:
            raise ValueError("CSV file must contain a 'url' column")
        
        urls = df['url'].tolist()
        results = self.predict_batch(urls)
        
        results_df = pd.DataFrame(results)
        return results_df


def interactive_mode():
    """Interactive prediction mode"""
    predictor = PhishingPredictor()
    
    print("="*60)
    print("PHISHING URL DETECTOR - INTERACTIVE MODE")
    print("="*60)
    print("Enter URLs to check (or 'quit' to exit)\n")
    
    while True:
        url = input("Enter URL: ").strip()
        
        if url.lower() in ['quit', 'exit', 'q']:
            print("\nGoodbye!")
            break
        
        if not url:
            continue
        
        try:
            result = predictor.predict(url)
            print(f"\n{'='*60}")
            print(f"URL: {result['url']}")
            print(f"Prediction: {result['prediction']}")
            if result['confidence']:
                print(f"Confidence: {result['confidence']:.2%}")
            print(f"{'='*60}\n")
        except Exception as e:
            print(f"Error: {e}\n")


def main():
    """Main prediction script"""
    print("\nPhishing URL Detector - Prediction Mode\n")
    print("Select mode:")
    print("1. Interactive mode (enter URLs manually)")
    print("2. Batch mode (predict from file)")
    print("3. Test with example URLs")
    
    choice = input("\nEnter choice (1-3): ").strip()
    
    if choice == '1':
        interactive_mode()
    
    elif choice == '2':
        filepath = input("Enter path to CSV file: ").strip()
        try:
            predictor = PhishingPredictor()
            results_df = predictor.predict_from_file(filepath)
            
            output_file = 'predictions_output.csv'
            results_df.to_csv(output_file, index=False)
            
            print(f"\n{'='*60}")
            print(f"Predictions saved to: {output_file}")
            print(f"{'='*60}")
            print("\nSummary:")
            print(results_df['prediction'].value_counts())
            
        except Exception as e:
            print(f"Error: {e}")
    
    elif choice == '3':
        # Test with example URLs
        test_urls = [
            "https://www.google.com",
            "https://www.github.com/login",
            "http://secure-banking-login.suspicious-site.com/verify-account.php?id=12345",
            "https://www.amazon.com",
            "http://192.168.1.1/admin/login.php",
            "https://paypal-secure-login.tk/update",
            "https://www.wikipedia.org",
        ]
        
        try:
            predictor = PhishingPredictor()
            print(f"\n{'='*60}")
            print("TESTING WITH EXAMPLE URLs")
            print(f"{'='*60}\n")
            
            for url in test_urls:
                result = predictor.predict(url)
                status = "⚠️ " if result['prediction'] == 'Phishing' else "✓ "
                print(f"{status}{result['prediction']:10} | {url}")
                if result['confidence']:
                    print(f"  Confidence: {result['confidence']:.2%}\n")
        
        except Exception as e:
            print(f"Error: {e}")
    
    else:
        print("Invalid choice!")


if __name__ == "__main__":
    main()
