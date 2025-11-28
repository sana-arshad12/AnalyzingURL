"""
Data Collection Module for Phishing URL Detection
Supports loading from multiple sources and formats
"""

import pandas as pd
import os


class URLDataLoader:
    """Load and combine URL datasets from multiple sources"""
    
    def __init__(self):
        self.safe_urls = []
        self.phishing_urls = []
    
    def load_safe_urls(self, filepath):
        """Load safe/legitimate URLs from file"""
        print(f"Loading safe URLs from {filepath}...")
        
        if filepath.endswith('.csv'):
            df = pd.read_csv(filepath)
            if 'url' in df.columns:
                urls = df['url'].tolist()
            else:
                urls = df.iloc[:, 0].tolist()
        elif filepath.endswith('.txt'):
            with open(filepath, 'r') as f:
                urls = [line.strip() for line in f if line.strip()]
        else:
            raise ValueError("File must be .csv or .txt")
        
        self.safe_urls.extend(urls)
        print(f"  Loaded {len(urls)} safe URLs")
        return len(urls)
    
    def load_phishing_urls(self, filepath):
        """Load phishing URLs from file"""
        print(f"Loading phishing URLs from {filepath}...")
        
        if filepath.endswith('.csv'):
            df = pd.read_csv(filepath)
            if 'url' in df.columns:
                urls = df['url'].tolist()
            else:
                urls = df.iloc[:, 0].tolist()
        elif filepath.endswith('.txt'):
            with open(filepath, 'r') as f:
                urls = [line.strip() for line in f if line.strip()]
        else:
            raise ValueError("File must be .csv or .txt")
        
        self.phishing_urls.extend(urls)
        print(f"  Loaded {len(urls)} phishing URLs")
        return len(urls)
    
    def create_combined_dataset(self, output_path='data/phishing_urls.csv'):
        """Combine safe and phishing URLs into single labeled dataset"""
        data = []
        
        # Add safe URLs with label 0
        for url in self.safe_urls:
            data.append({'url': url, 'label': 0})
        
        # Add phishing URLs with label 1
        for url in self.phishing_urls:
            data.append({'url': url, 'label': 1})
        
        df = pd.DataFrame(data)
        
        # Shuffle the dataset
        df = df.sample(frac=1, random_state=42).reset_index(drop=True)
        
        # Save combined dataset
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        df.to_csv(output_path, index=False)
        
        print(f"\n✓ Combined dataset created: {output_path}")
        print(f"  Total URLs: {len(df)}")
        print(f"  Safe URLs: {len(self.safe_urls)}")
        print(f"  Phishing URLs: {len(self.phishing_urls)}")
        print(f"\nClass distribution:")
        print(df['label'].value_counts())
        
        return df
    
    def get_statistics(self):
        """Get statistics about loaded URLs"""
        total = len(self.safe_urls) + len(self.phishing_urls)
        if total == 0:
            return "No URLs loaded yet"
        
        stats = {
            'total': total,
            'safe': len(self.safe_urls),
            'phishing': len(self.phishing_urls),
            'safe_percentage': (len(self.safe_urls) / total) * 100,
            'phishing_percentage': (len(self.phishing_urls) / total) * 100
        }
        return stats


def main():
    """Load datasets and create combined dataset"""
    loader = URLDataLoader()
    
    # Check if separate datasets exist
    safe_file = 'data/safe_urls.txt'
    phishing_file = 'data/phishing_urls.txt'
    
    if os.path.exists(safe_file) and os.path.exists(phishing_file):
        loader.load_safe_urls(safe_file)
        loader.load_phishing_urls(phishing_file)
        loader.create_combined_dataset()
    else:
        print("Note: Create two files:")
        print(f"  1. {safe_file} - One safe URL per line")
        print(f"  2. {phishing_file} - One phishing URL per line")
        print("\nOr run generate_sample_data.py for sample data")


if __name__ == "__main__":
    main()
