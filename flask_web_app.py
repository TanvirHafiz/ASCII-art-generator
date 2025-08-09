#!/usr/bin/env python3
"""
Flask-based ASCII Art Generator Web Interface
A simple and reliable web application for converting images to ASCII art.
"""

import os
import tempfile
import base64
from io import BytesIO
from flask import Flask, render_template, request, jsonify, send_file
from flask_cors import CORS
from PIL import Image
from ascii_art_generator import ASCIIArtGenerator

app = Flask(__name__)
CORS(app)

# Initialize the ASCII art generator
generator = ASCIIArtGenerator()

@app.route('/')
def index():
    """Serve the main page"""
    return render_template('index.html')

@app.route('/convert', methods=['POST'])
def convert_image():
    """Convert uploaded image to ASCII art"""
    try:
        # Get form data
        width = int(request.form.get('width', 80))
        detailed = request.form.get('detailed') == 'true'
        
        # Get uploaded file
        if 'image' not in request.files:
            return jsonify({'error': 'No image file provided'}), 400
        
        file = request.files['image']
        if file.filename == '':
            return jsonify({'error': 'No image file selected'}), 400
        
        # Save uploaded file temporarily
        with tempfile.NamedTemporaryFile(delete=False, suffix='.png') as tmp_file:
            file.save(tmp_file.name)
            temp_path = tmp_file.name
        
        # Generate ASCII art
        ascii_art = generator.image_to_ascii(temp_path, width=width, detailed=detailed)
        
        # Clean up
        os.unlink(temp_path)
        
        if ascii_art is None:
            return jsonify({'error': 'Failed to process image'}), 500
        
        return jsonify({'ascii_art': ascii_art})
        
    except Exception as e:
        return jsonify({'error': f'Error processing image: {str(e)}'}), 500

@app.route('/download', methods=['POST'])
def download_ascii():
    """Download ASCII art as text file"""
    try:
        ascii_art = request.json.get('ascii_art')
        if not ascii_art:
            return jsonify({'error': 'No ASCII art provided'}), 400
        
        # Create temporary file
        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as tmp_file:
            tmp_file.write(ascii_art)
            temp_path = tmp_file.name
        
        return send_file(temp_path, as_attachment=True, download_name='ascii_art.txt')
        
    except Exception as e:
        return jsonify({'error': f'Error creating download: {str(e)}'}), 500

if __name__ == '__main__':
    # Create templates directory if it doesn't exist
    os.makedirs('templates', exist_ok=True)
    
    print("🚀 Starting ASCII Art Generator Web App...")
    print("📱 Open your browser to: http://127.0.0.1:5000")
    
    app.run(debug=True, host='127.0.0.1', port=5000)
