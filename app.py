"""
Web Application for Phishing URL Detection
Flask-based interface with real-time predictions
"""

from flask import Flask, render_template, request, jsonify, send_file
import pandas as pd
import joblib
import os
from feature_extraction import URLFeatureExtractor
from datetime import datetime
import json

app = Flask(__name__)

# Global variables for model
model = None
scaler = None
feature_extractor = None
model_loaded = False
prediction_history = []  # Store prediction history

def load_model():
    """Load trained model and scaler"""
    global model, scaler, feature_extractor, model_loaded
    
    model_path = 'models/best_model.pkl'
    scaler_path = 'models/scaler.pkl'
    
    try:
        if os.path.exists(model_path) and os.path.exists(scaler_path):
            model = joblib.load(model_path)
            scaler = joblib.load(scaler_path)
            feature_extractor = URLFeatureExtractor()
            model_loaded = True
            print("✓ Model loaded successfully")
        else:
            print("⚠ Model not found. Please train the model first.")
            model_loaded = False
    except Exception as e:
        print(f"Error loading model: {e}")
        model_loaded = False

def predict_url(url):
    """Predict if URL is phishing or safe"""
    if not model_loaded:
        return {'error': 'Model not loaded. Please train the model first.'}
    
    try:
        # Extract features
        features = feature_extractor.extract_features(url)
        features_df = pd.DataFrame([features])
        
        # Scale features
        features_scaled = scaler.transform(features_df)
        
        # Predict
        prediction = model.predict(features_scaled)[0]
        
        # Get probability if available
        if hasattr(model, 'predict_proba'):
            probability = model.predict_proba(features_scaled)[0]
            confidence = float(probability[prediction]) * 100
        else:
            confidence = None
        
        result = {
            'url': url,
            'prediction': 'Phishing' if prediction == 1 else 'Safe',
            'label': int(prediction),
            'confidence': round(confidence, 2) if confidence else None,
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
        
        return result
    
    except Exception as e:
        return {'error': str(e)}

@app.route('/')
def index():
    """Main page"""
    return render_template('index.html', model_loaded=model_loaded)

@app.route('/predict', methods=['POST'])
def predict():
    """Handle prediction requests"""
    global prediction_history
    
    data = request.get_json()
    url = data.get('url', '').strip()
    
    if not url:
        return jsonify({'error': 'Please enter a URL'})
    
    result = predict_url(url)
    
    # Add to history
    if 'error' not in result:
        prediction_history.append(result)
        # Keep only last 100 predictions
        if len(prediction_history) > 100:
            prediction_history = prediction_history[-100:]
    
    return jsonify(result)

@app.route('/batch_predict', methods=['POST'])
def batch_predict():
    """Handle batch prediction from text area"""
    data = request.get_json()
    urls = data.get('urls', '').strip().split('\n')
    urls = [url.strip() for url in urls if url.strip()]
    
    if not urls:
        return jsonify({'error': 'Please enter at least one URL'})
    
    results = []
    for url in urls[:50]:  # Limit to 50 URLs
        result = predict_url(url)
        results.append(result)
    
    return jsonify({'results': results, 'total': len(results)})

@app.route('/status')
def status():
    """Check model status"""
    return jsonify({
        'model_loaded': model_loaded,
        'model_path': 'models/best_model.pkl',
        'ready': model_loaded,
        'history_count': len(prediction_history)
    })

@app.route('/history')
def history():
    """Get prediction history"""
    return jsonify({
        'history': prediction_history[-50:],  # Last 50 predictions
        'total': len(prediction_history)
    })

@app.route('/export_history')
def export_history():
    """Export prediction history as CSV"""
    if not prediction_history:
        return jsonify({'error': 'No history to export'})
    
    try:
        # Create DataFrame from history
        df = pd.DataFrame(prediction_history)
        
        # Save to CSV
        filename = f'prediction_history_{datetime.now().strftime("%Y%m%d_%H%M%S")}.csv'
        filepath = os.path.join('reports', filename)
        os.makedirs('reports', exist_ok=True)
        df.to_csv(filepath, index=False)
        
        return send_file(filepath, as_attachment=True, download_name=filename)
    except Exception as e:
        return jsonify({'error': str(e)})

@app.route('/clear_history', methods=['POST'])
def clear_history():
    """Clear prediction history"""
    global prediction_history
    prediction_history = []
    return jsonify({'success': True, 'message': 'History cleared'})

if __name__ == '__main__':
    # Load model at startup
    load_model()
    
    # Run Flask app
    print("\n" + "="*60)
    print("🌐 PHISHING URL DETECTOR - WEB APPLICATION")
    print("="*60)
    print(f"Status: {'✓ Ready' if model_loaded else '⚠ Model not loaded'}")
    print("\nStarting server...")
    print("Open your browser and go to: http://127.0.0.1:5000")
    print("Press CTRL+C to stop the server")
    print("="*60 + "\n")
    
    app.run(debug=True, host='127.0.0.1', port=5000)
