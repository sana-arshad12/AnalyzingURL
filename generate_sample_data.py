"""
Sample Dataset Generator for Phishing URL Detection
Generates a sample dataset for testing the phishing detection system
"""

import pandas as pd
import os


def generate_sample_dataset():
    """Generate a sample dataset with safe and phishing URLs"""
    
    # Safe URLs (legitimate websites)
    safe_urls = [
        "https://www.google.com",
        "https://www.github.com",
        "https://www.amazon.com",
        "https://www.wikipedia.org",
        "https://www.facebook.com",
        "https://www.twitter.com",
        "https://www.linkedin.com",
        "https://www.microsoft.com",
        "https://www.apple.com",
        "https://www.stackoverflow.com",
        "https://www.reddit.com",
        "https://www.youtube.com",
        "https://www.netflix.com",
        "https://www.spotify.com",
        "https://www.dropbox.com",
        "https://docs.google.com",
        "https://www.bbc.com",
        "https://www.cnn.com",
        "https://www.python.org",
        "https://www.java.com",
        "https://www.oracle.com",
        "https://www.ibm.com",
        "https://www.intel.com",
        "https://www.adobe.com",
        "https://www.wordpress.com",
        "https://www.medium.com",
        "https://www.coursera.org",
        "https://www.udemy.com",
        "https://www.github.io",
        "https://www.npmjs.com",
        "https://www.pypi.org",
        "https://www.slack.com",
        "https://www.zoom.us",
        "https://www.paypal.com",
        "https://www.ebay.com",
        "https://www.walmart.com",
        "https://www.target.com",
        "https://www.bestbuy.com",
        "https://www.nih.gov",
        "https://www.who.int",
    ]
    
    # Phishing URLs (suspicious patterns)
    phishing_urls = [
        "http://secure-login-verify-account.suspicious-site.com/update?id=12345",
        "http://192.168.1.1/admin/login.php",
        "https://paypal-secure-login.tk/verify/account.php?id=user123",
        "http://amazon-account-update.xyz/signin?email=test@email.com",
        "http://facebook-security-check.ml/confirm/identity.html",
        "https://apple-id-locked.cf/unlock?userid=12345",
        "http://banking-secure-login.gq/verify-account.php",
        "http://microsoft-account-recovery.tk/reset-password.asp",
        "https://google-security-alert.ml/verify?email=user@gmail.com",
        "http://netflix-payment-update.cf/billing-info.php",
        "http://account-suspended-verify.tk/confirm.html",
        "https://secure-banking-login.ga/authenticate.php?id=99999",
        "http://your-package-delivery.ml/track?id=abc123",
        "http://linkedin-job-alert.tk/apply?job=12345",
        "http://twitter-verify-account.cf/confirm-identity.php",
        "https://instagram-security-team.ml/verify?user=testuser",
        "http://dropbox-file-share.tk/download.php?file=document",
        "http://adobe-license-expired.cf/renew.html",
        "http://verify-your-identity-now.ml/confirm?id=user",
        "https://urgent-security-update.tk/install-now.php",
        "http://account-will-be-closed.ga/verify-now.html",
        "http://confirm-your-email-address.cf/verify.php",
        "http://update-payment-information.ml/billing.asp",
        "https://security-alert-action-required.tk/respond.php",
        "http://claim-your-prize-now.ga/winner.html",
        "http://free-gift-card-generator.ml/generate?amount=100",
        "https://work-from-home-opportunity.tk/signup.php",
        "http://weight-loss-miracle-pill.cf/order-now.html",
        "http://irs-tax-refund-pending.ml/claim?ssn=123456789",
        "http://verify-account-suspended.tk/unlock?user=test",
        "https://bank-of-america-alert.ml/secure-login.php",
        "http://wells-fargo-security.tk/verify-identity.asp",
        "http://chase-bank-update.cf/signin?account=12345",
        "https://citibank-account-locked.ga/unlock-now.php",
        "http://capitalone-fraud-alert.ml/verify.html",
        "http://usps-package-tracking.tk/track?id=abc",
        "http://fedex-delivery-failed.cf/reschedule.php",
        "http://dhl-shipment-notification.ml/track.asp",
        "https://ups-package-delivery.tk/confirm-address.php",
        "http://amazon-prime-renewal.ga/update-payment.html",
    ]
    
    # Create dataframe
    data = []
    
    # Add safe URLs with label 0
    for url in safe_urls:
        data.append({'url': url, 'label': 0})
    
    # Add phishing URLs with label 1
    for url in phishing_urls:
        data.append({'url': url, 'label': 1})
    
    df = pd.DataFrame(data)
    
    # Shuffle the dataset
    df = df.sample(frac=1, random_state=42).reset_index(drop=True)
    
    # Save to CSV
    os.makedirs('data', exist_ok=True)
    output_path = 'data/phishing_urls.csv'
    df.to_csv(output_path, index=False)
    
    print(f"✓ Sample dataset generated: {output_path}")
    print(f"  Total URLs: {len(df)}")
    print(f"  Safe URLs: {len(safe_urls)}")
    print(f"  Phishing URLs: {len(phishing_urls)}")
    print(f"\nClass distribution:")
    print(df['label'].value_counts())
    
    return df


if __name__ == "__main__":
    print("Generating sample dataset...\n")
    generate_sample_dataset()
    print("\n✓ Done! You can now run 'python train_model.py' to train the model.")
