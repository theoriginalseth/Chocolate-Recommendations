"""Flask application for Cigar Recommendations."""

from flask import Flask, render_template, jsonify, request
from flask_cors import CORS
from src.models import get_all_flavors, get_flavor_recommendation

app = Flask(__name__, template_folder='templates', static_folder='static')
CORS(app)


@app.route('/')
def index():
    """Serve the main application page."""
    return render_template('index.html')


@app.route('/api/flavors')
def api_flavors():
    """Get all available flavor notes."""
    flavors = get_all_flavors()
    return jsonify(flavors)


@app.route('/api/recommendation/<flavor_id>')
def api_recommendation(flavor_id):
    """Get recommendations for a specific flavor."""
    recommendation = get_flavor_recommendation(flavor_id)
    
    if not recommendation:
        return jsonify({"error": "Flavor not found"}), 404
    
    return jsonify({
        "flavor_id": flavor_id,
        "flavor": recommendation.get("name"),
        "description": recommendation.get("description"),
        "cigars": recommendation.get("cigars", []),
        "alcohol": recommendation.get("alcohol", [])
    })


@app.route('/api/recommendation', methods=['POST'])
def api_recommendation_post():
    """Get recommendations with optional cigar and/or alcohol."""
    data = request.get_json()
    flavor_id = data.get('flavor')
    include_cigar = data.get('include_cigar', True)
    include_alcohol = data.get('include_alcohol', True)
    
    recommendation = get_flavor_recommendation(flavor_id)
    
    if not recommendation:
        return jsonify({"error": "Flavor not found"}), 404
    
    response = {
        "flavor_id": flavor_id,
        "flavor": recommendation.get("name"),
        "description": recommendation.get("description")
    }
    
    if include_cigar:
        response["cigars"] = recommendation.get("cigars", [])
    
    if include_alcohol:
        response["alcohol"] = recommendation.get("alcohol", [])
    
    return jsonify(response)


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors."""
    return jsonify({"error": "Not found"}), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors."""
    return jsonify({"error": "Internal server error"}), 500


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
