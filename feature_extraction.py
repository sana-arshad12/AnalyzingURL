"""
Feature Extraction Module for Phishing URL Detection
Extracts various features from URLs to use in machine learning models
"""

import re
import tldextract
from urllib.parse import urlparse
import pandas as pd
import numpy as np


class URLFeatureExtractor:
    """Extract features from URLs for phishing detection"""
    
    def __init__(self):
        self.suspicious_words = ['login', 'verify', 'account', 'update', 'secure', 
                                'banking', 'confirm', 'password', 'admin', 'signin',
                                'alert', 'suspended', 'locked', 'urgent', 'security',
                                'verification', 'authenticate', 'validation', 'restore']
        self.suspicious_tlds = ['.tk', '.ml', '.ga', '.cf', '.gq', '.cc', '.pw', '.xyz']
        self.brand_names = ['paypal', 'amazon', 'microsoft', 'google', 'apple', 
                           'facebook', 'instagram', 'netflix', 'bank', 'chase',
                           'wellsfargo', 'citibank', 'bankofamerica', 'americanexpress']
    
    def extract_features(self, url):
        """Extract all features from a single URL"""
        features = {}
        
        # Basic URL features
        features['url_length'] = len(url)
        features['num_dots'] = url.count('.')
        features['num_hyphens'] = url.count('-')
        features['num_underscores'] = url.count('_')
        features['num_slashes'] = url.count('/')
        features['num_questions'] = url.count('?')
        features['num_equals'] = url.count('=')
        features['num_at'] = url.count('@')
        features['num_ampersand'] = url.count('&')
        features['num_percent'] = url.count('%')
        
        # Parse URL components
        try:
            parsed = urlparse(url)
            extracted = tldextract.extract(url)
            
            # Domain features
            features['domain_length'] = len(extracted.domain)
            features['subdomain_length'] = len(extracted.subdomain)
            features['has_subdomain'] = 1 if extracted.subdomain else 0
            features['num_subdomains'] = len(extracted.subdomain.split('.')) if extracted.subdomain else 0
            
            # Path features
            features['path_length'] = len(parsed.path)
            features['query_length'] = len(parsed.query)
            
            # Protocol features
            features['is_https'] = 1 if parsed.scheme == 'https' else 0
            features['has_port'] = 1 if parsed.port else 0
            
            # Suspicious patterns
            features['has_ip'] = 1 if self._has_ip_address(url) else 0
            features['num_digits'] = sum(c.isdigit() for c in url)
            features['num_suspicious_words'] = sum(1 for word in self.suspicious_words if word in url.lower())
            
            # Special character ratios
            features['digit_ratio'] = sum(c.isdigit() for c in url) / len(url)
            features['letter_ratio'] = sum(c.isalpha() for c in url) / len(url)
            features['special_char_ratio'] = sum(not c.isalnum() for c in url) / len(url)
            
            # Domain reputation indicators
            features['domain_has_numbers'] = 1 if any(c.isdigit() for c in extracted.domain) else 0
            features['tld_length'] = len(extracted.suffix)
            
            # Enhanced phishing detection features
            features['suspicious_tld'] = 1 if any(tld in url.lower() for tld in self.suspicious_tlds) else 0
            features['has_brand_name'] = 1 if any(brand in url.lower() for brand in self.brand_names) else 0
            features['brand_with_hyphen'] = 1 if any(brand + '-' in url.lower() or '-' + brand in url.lower() for brand in self.brand_names) else 0
            features['multiple_subdomains'] = 1 if features['num_subdomains'] >= 2 else 0
            features['long_subdomain'] = 1 if features['subdomain_length'] > 20 else 0
            features['has_suspicious_pattern'] = self._check_suspicious_patterns(url, extracted)
            
        except Exception as e:
            print(f"Error parsing URL {url}: {e}")
            # Fill with default values if parsing fails
            for key in ['domain_length', 'subdomain_length', 'has_subdomain', 'num_subdomains',
                       'path_length', 'query_length', 'is_https', 'has_port', 'has_ip',
                       'num_digits', 'num_suspicious_words', 'digit_ratio', 'letter_ratio',
                       'special_char_ratio', 'domain_has_numbers', 'tld_length',
                       'suspicious_tld', 'has_brand_name', 'brand_with_hyphen', 
                       'multiple_subdomains', 'long_subdomain', 'has_suspicious_pattern']:
                if key not in features:
                    features[key] = 0
        
        return features
    
    def _has_ip_address(self, url):
        """Check if URL contains an IP address"""
        ip_pattern = re.compile(r'\b(?:\d{1,3}\.){3}\d{1,3}\b')
        return bool(ip_pattern.search(url))
    
    def _check_suspicious_patterns(self, url, extracted):
        """Check for suspicious phishing patterns"""
        score = 0
        url_lower = url.lower()
        
        # Brand name in subdomain but not main domain
        if extracted.subdomain:
            for brand in self.brand_names:
                if brand in extracted.subdomain.lower() and brand not in extracted.domain.lower():
                    score += 3
        
        # Suspicious TLD
        if any(tld in url_lower for tld in self.suspicious_tlds):
            score += 2
        
        # Multiple hyphens in domain/subdomain
        if (extracted.subdomain.count('-') + extracted.domain.count('-')) >= 2:
            score += 1
        
        # Combination of brand name + suspicious word
        has_brand = any(brand in url_lower for brand in self.brand_names)
        has_suspicious = any(word in url_lower for word in self.suspicious_words)
        if has_brand and has_suspicious:
            score += 2
        
        # URL mimicking pattern (brand.something-suspicious.tld)
        if '.' in extracted.subdomain and any(brand in extracted.subdomain.lower() for brand in self.brand_names):
            score += 2
        
        return 1 if score >= 3 else 0
    
    def extract_features_from_dataframe(self, df, url_column='url'):
        """Extract features from all URLs in a dataframe"""
        features_list = []
        
        for idx, row in df.iterrows():
            url = row[url_column]
            features = self.extract_features(url)
            features_list.append(features)
        
        features_df = pd.DataFrame(features_list)
        return features_df


if __name__ == "__main__":
    # Test the feature extraction
    extractor = URLFeatureExtractor()
    
    test_urls = [
        "https://www.google.com",
        "http://secure-login-verify-account.suspicious-site.com/update?id=12345",
        "http://192.168.1.1/admin/login.php"
    ]
    
    for url in test_urls:
        print(f"\nURL: {url}")
        features = extractor.extract_features(url)
        for key, value in list(features.items())[:10]:  # Show first 10 features
            print(f"  {key}: {value}")
