"""
Model Training Script for Phishing URL Detection
Trains multiple ML models and evaluates their performance
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.metrics import (accuracy_score, precision_score, recall_score, 
                            f1_score, confusion_matrix, classification_report)
from sklearn.preprocessing import StandardScaler
import joblib
import os
from datetime import datetime
from feature_extraction import URLFeatureExtractor


class PhishingDetector:
    """Train and evaluate phishing detection models"""
    
    def __init__(self):
        self.models = {
            'Random Forest': RandomForestClassifier(n_estimators=100, random_state=42),
            'Logistic Regression': LogisticRegression(max_iter=1000, random_state=42),
            'SVM': SVC(kernel='rbf', random_state=42)
        }
        self.scaler = StandardScaler()
        self.feature_extractor = URLFeatureExtractor()
        self.best_model = None
        self.best_model_name = None
        self.best_accuracy = 0
        
    def load_data(self, filepath):
        """Load URL dataset from CSV"""
        print(f"Loading data from {filepath}...")
        df = pd.read_csv(filepath)
        print(f"Loaded {len(df)} URLs")
        print(f"Class distribution:\n{df['label'].value_counts()}")
        return df
    
    def prepare_features(self, df):
        """Extract features from URLs"""
        print("\nExtracting features from URLs...")
        X = self.feature_extractor.extract_features_from_dataframe(df)
        y = df['label'].values
        print(f"Extracted {X.shape[1]} features")
        return X, y
    
    def train_models(self, X_train, y_train, X_test, y_test):
        """Train multiple models and compare performance"""
        results = {}
        
        # Scale features
        X_train_scaled = self.scaler.fit_transform(X_train)
        X_test_scaled = self.scaler.transform(X_test)
        
        print("\n" + "="*60)
        print("Training Models...")
        print("="*60)
        
        for name, model in self.models.items():
            print(f"\nTraining {name}...")
            
            # Train model
            model.fit(X_train_scaled, y_train)
            
            # Predictions
            y_pred = model.predict(X_test_scaled)
            
            # Evaluate
            accuracy = accuracy_score(y_test, y_pred)
            precision = precision_score(y_test, y_pred)
            recall = recall_score(y_test, y_pred)
            f1 = f1_score(y_test, y_pred)
            
            # Cross-validation score
            cv_scores = cross_val_score(model, X_train_scaled, y_train, cv=5)
            
            results[name] = {
                'model': model,
                'accuracy': accuracy,
                'precision': precision,
                'recall': recall,
                'f1_score': f1,
                'cv_mean': cv_scores.mean(),
                'cv_std': cv_scores.std(),
                'y_pred': y_pred,
                'confusion_matrix': confusion_matrix(y_test, y_pred)
            }
            
            print(f"  Accuracy: {accuracy:.4f}")
            print(f"  Precision: {precision:.4f}")
            print(f"  Recall: {recall:.4f}")
            print(f"  F1-Score: {f1:.4f}")
            print(f"  Cross-Validation: {cv_scores.mean():.4f} (+/- {cv_scores.std():.4f})")
            
            # Track best model
            if accuracy > self.best_accuracy:
                self.best_accuracy = accuracy
                self.best_model = model
                self.best_model_name = name
        
        return results
    
    def generate_report(self, results, y_test):
        """Generate comprehensive accuracy report"""
        os.makedirs('reports', exist_ok=True)
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        report_file = f"reports/accuracy_report_{timestamp}.txt"
        
        print(f"\n{'='*60}")
        print("PHISHING URL DETECTION - ACCURACY REPORT")
        print(f"{'='*60}")
        
        with open(report_file, 'w') as f:
            f.write("="*60 + "\n")
            f.write("PHISHING URL DETECTION - ACCURACY REPORT\n")
            f.write("="*60 + "\n")
            f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            
            # Model comparison
            f.write("\nMODEL COMPARISON:\n")
            f.write("-"*60 + "\n")
            print("\nMODEL COMPARISON:")
            print("-"*60)
            
            comparison_df = pd.DataFrame({
                'Model': list(results.keys()),
                'Accuracy': [r['accuracy'] for r in results.values()],
                'Precision': [r['precision'] for r in results.values()],
                'Recall': [r['recall'] for r in results.values()],
                'F1-Score': [r['f1_score'] for r in results.values()],
                'CV Score': [r['cv_mean'] for r in results.values()]
            })
            
            comparison_str = comparison_df.to_string(index=False)
            f.write(comparison_str + "\n\n")
            print(comparison_str)
            
            # Best model details
            f.write("\n" + "="*60 + "\n")
            f.write(f"BEST MODEL: {self.best_model_name}\n")
            f.write("="*60 + "\n")
            print(f"\n{'='*60}")
            print(f"BEST MODEL: {self.best_model_name}")
            print(f"{'='*60}")
            
            best_results = results[self.best_model_name]
            
            # Detailed classification report
            y_pred = best_results['y_pred']
            report = classification_report(y_test, y_pred, 
                                          target_names=['Safe', 'Phishing'])
            f.write("\nDetailed Classification Report:\n")
            f.write(report + "\n")
            print("\nDetailed Classification Report:")
            print(report)
            
            # Confusion Matrix
            cm = best_results['confusion_matrix']
            f.write("\nConfusion Matrix:\n")
            f.write(f"                Predicted Safe  Predicted Phishing\n")
            f.write(f"Actual Safe          {cm[0][0]:5d}           {cm[0][1]:5d}\n")
            f.write(f"Actual Phishing      {cm[1][0]:5d}           {cm[1][1]:5d}\n")
            
        print(f"\n✓ Report saved to: {report_file}")
        
        # Generate visualizations
        self.plot_results(results, y_test, timestamp)
        
        return report_file
    
    def plot_results(self, results, y_test, timestamp):
        """Generate visualization plots"""
        # Model comparison plot
        fig, axes = plt.subplots(2, 2, figsize=(14, 10))
        fig.suptitle('Phishing URL Detection - Model Performance', fontsize=16, fontweight='bold')
        
        # Accuracy comparison
        models = list(results.keys())
        accuracies = [r['accuracy'] for r in results.values()]
        axes[0, 0].bar(models, accuracies, color=['#2ecc71', '#3498db', '#e74c3c'])
        axes[0, 0].set_ylabel('Accuracy')
        axes[0, 0].set_title('Model Accuracy Comparison')
        axes[0, 0].set_ylim([0, 1])
        for i, v in enumerate(accuracies):
            axes[0, 0].text(i, v + 0.02, f'{v:.3f}', ha='center', fontweight='bold')
        
        # Precision, Recall, F1 comparison
        metrics_df = pd.DataFrame({
            'Precision': [r['precision'] for r in results.values()],
            'Recall': [r['recall'] for r in results.values()],
            'F1-Score': [r['f1_score'] for r in results.values()]
        }, index=models)
        
        metrics_df.plot(kind='bar', ax=axes[0, 1])
        axes[0, 1].set_title('Precision, Recall, and F1-Score Comparison')
        axes[0, 1].set_ylabel('Score')
        axes[0, 1].set_ylim([0, 1])
        axes[0, 1].legend(loc='lower right')
        axes[0, 1].tick_params(axis='x', rotation=45)
        
        # Confusion matrix for best model
        best_cm = results[self.best_model_name]['confusion_matrix']
        sns.heatmap(best_cm, annot=True, fmt='d', cmap='Blues', ax=axes[1, 0],
                   xticklabels=['Safe', 'Phishing'],
                   yticklabels=['Safe', 'Phishing'])
        axes[1, 0].set_title(f'Confusion Matrix - {self.best_model_name}')
        axes[1, 0].set_ylabel('Actual')
        axes[1, 0].set_xlabel('Predicted')
        
        # Cross-validation scores
        cv_means = [r['cv_mean'] for r in results.values()]
        cv_stds = [r['cv_std'] for r in results.values()]
        axes[1, 1].bar(models, cv_means, yerr=cv_stds, capsize=5, 
                      color=['#2ecc71', '#3498db', '#e74c3c'], alpha=0.7)
        axes[1, 1].set_ylabel('Cross-Validation Score')
        axes[1, 1].set_title('Cross-Validation Performance')
        axes[1, 1].set_ylim([0, 1])
        
        plt.tight_layout()
        plot_file = f'reports/model_comparison_{timestamp}.png'
        plt.savefig(plot_file, dpi=300, bbox_inches='tight')
        print(f"✓ Visualization saved to: {plot_file}")
        plt.close()
    
    def save_model(self, model_name='best_model'):
        """Save the best trained model"""
        os.makedirs('models', exist_ok=True)
        
        model_path = f'models/{model_name}.pkl'
        scaler_path = f'models/scaler.pkl'
        
        joblib.dump(self.best_model, model_path)
        joblib.dump(self.scaler, scaler_path)
        
        print(f"\n✓ Best model ({self.best_model_name}) saved to: {model_path}")
        print(f"✓ Scaler saved to: {scaler_path}")


def main():
    """Main training pipeline"""
    # Initialize detector
    detector = PhishingDetector()
    
    # Load data
    data_path = 'data/phishing_urls.csv'
    if not os.path.exists(data_path):
        print(f"Error: Dataset not found at {data_path}")
        print("\nPlease create a CSV file with columns: 'url' and 'label'")
        print("  - url: The URL string")
        print("  - label: 0 (safe) or 1 (phishing)")
        return
    
    df = detector.load_data(data_path)
    
    # Extract features
    X, y = detector.prepare_features(df)
    
    # Split data
    print("\nSplitting data (80% train, 20% test)...")
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    print(f"Training set: {len(X_train)} samples")
    print(f"Test set: {len(X_test)} samples")
    
    # Train models
    results = detector.train_models(X_train, y_train, X_test, y_test)
    
    # Generate report
    detector.generate_report(results, y_test)
    
    # Save best model
    detector.save_model()
    
    print("\n" + "="*60)
    print("Training Complete!")
    print("="*60)


if __name__ == "__main__":
    main()
