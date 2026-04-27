"""
Flask API for Web Search - Cloud Ready
Deployed on: Render, Replit, or similar cloud platforms
"""

from ddgs import DDGS
from flask import Flask, jsonify, request
from flask_cors import CORS
import os

app = Flask(__name__)
CORS(app)

def get_top5_google_results(keyword):
    """Get top 5 search results for a keyword"""
    results = []
    
    try:
        # Search using DuckDuckGo and get top 5 results (text only, no ads/videos/images)
        ddgs = DDGS()
        search_results = ddgs.text(keyword, max_results=5)
        
        for result in search_results:
            results.append({
                "title": result.get('title', ''),
                "url": result.get('href', '')
            })
    except Exception as e:
        return {"error": str(e)}, 500
    
    return results


@app.route('/search', methods=['POST'])
def search():
    """API endpoint for search - accepts JSON with 'keyword' field"""
    data = request.json
    
    if not data or 'keyword' not in data:
        return jsonify({"error": "Missing 'keyword' field"}), 400
    
    keyword = data.get('keyword', '').strip()
    
    if not keyword:
        return jsonify({"error": "Keyword cannot be empty"}), 400
    
    results = get_top5_google_results(keyword)
    
    if isinstance(results, tuple):  # Error case
        return jsonify(results[0]), results[1]
    
    return jsonify({
        "keyword": keyword,
        "count": len(results),
        "results": results
    }), 200


@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({"status": "API is running"}), 200


@app.route('/', methods=['GET'])
def home():
    """Welcome endpoint"""
    return jsonify({
        "message": "Web Search API",
        "endpoints": {
            "search": "POST /search with {\"keyword\": \"your search term\"}",
            "health": "GET /health"
        }
    }), 200


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    print(f"🚀 Starting Search API Server on port {port}")
    print(f"📌 POST /search - Search for results")
    print(f"📌 GET /health - Health check")
    app.run(debug=False, host='0.0.0.0', port=port)
