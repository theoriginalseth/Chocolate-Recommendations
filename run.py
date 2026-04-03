#!/usr/bin/env python
"""
Run script for Cigar Recommendations Flask app.
This script ensures proper Python path setup before launching the Flask server.
"""

import sys
import os

# Add the project root to Python path
project_root = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, project_root)

# Now import and run the Flask app
from src.app import app

if __name__ == "__main__":
    print("=" * 60)
    print("🍫 Cigar & Chocolate Recommendations")
    print("=" * 60)
    print("\n🌐 Web Server starting...")
    print("📱 Open your browser and go to: http://localhost:5000")
    print("🛑 Press CTRL+C to stop the server\n")
    print("=" * 60)
    
    app.run(debug=True, host='0.0.0.0', port=5000, use_reloader=False)
