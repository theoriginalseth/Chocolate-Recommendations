"""
Main entry point for Cigar Recommendations application.
"""

import sys
import os

# Add parent directory to path to allow imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.app import app


if __name__ == "__main__":
    print("Starting Cigar & Chocolate Recommendations Server...")
    print("🌐 Open your browser and go to http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)
