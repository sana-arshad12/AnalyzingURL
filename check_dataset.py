"""
Dataset Management Script
Check dataset status and reload if needed
"""

import os
import sys
from data_loader import URLDataLoader

def check_dataset():
    """Check current dataset status"""
    safe_file = 'data/safe_urls.txt'
    phishing_file = 'data/phishing_urls.txt'
    combined_file = 'data/phishing_urls.csv'
    
    print("="*60)
    print("DATASET STATUS CHECK")
    print("="*60)
    
    # Check if separate files exist
    safe_exists = os.path.exists(safe_file)
    phishing_exists = os.path.exists(phishing_file)
    combined_exists = os.path.exists(combined_file)
    
    print(f"\n✓ Safe URLs file: {'Found' if safe_exists else 'Not Found'}")
    print(f"✓ Phishing URLs file: {'Found' if phishing_exists else 'Not Found'}")
    print(f"✓ Combined dataset: {'Found' if combined_exists else 'Not Found'}")
    
    if safe_exists and phishing_exists:
        # Count lines
        with open(safe_file, 'r', encoding='utf-8') as f:
            safe_count = len([line for line in f if line.strip()])
        
        with open(phishing_file, 'r', encoding='utf-8') as f:
            phishing_count = len([line for line in f if line.strip()])
        
        print(f"\n📊 Dataset Statistics:")
        print(f"   Safe URLs: {safe_count}")
        print(f"   Phishing URLs: {phishing_count}")
        print(f"   Total: {safe_count + phishing_count}")
        
        # Ask if user wants to reload
        print("\n" + "="*60)
        choice = input("\nDo you want to reload the combined dataset? (y/n): ").lower()
        
        if choice == 'y':
            loader = URLDataLoader()
            loader.load_safe_urls(safe_file)
            loader.load_phishing_urls(phishing_file)
            loader.create_combined_dataset()
            
            print("\n✓ Dataset reloaded successfully!")
            print("\nNext step: Run 'python train_model.py' to retrain the model")
        else:
            print("\nDataset not reloaded. Using existing data.")
    else:
        print("\n⚠ Missing dataset files!")
        print("\nPlease create:")
        print(f"  1. {safe_file} - One safe URL per line")
        print(f"  2. {phishing_file} - One phishing URL per line")

def main():
    check_dataset()

if __name__ == "__main__":
    main()
