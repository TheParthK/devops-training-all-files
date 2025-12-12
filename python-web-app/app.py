from flask import Flask, jsonify
from datetime import datetime

# Create Flask application instance
app = Flask(__name__)

# Define a simple route
@app.route('/')
def hello():
    return jsonify({
        'message': 'Hello from Docker Container!',
        'timestamp': datetime.now().isoformat(),
        'status': 'running'
    })

# Define an API endpoint
@app.route('/api/status')
def status():
    return jsonify({
        'status': 'online',
        'service': 'Python Flask Web App',
        'version': '1.0',
        'timestamp': datetime.now().isoformat()
    })

# Define a dynamic route
@app.route('/api/hello/<name>')
def greet(name):
    return jsonify({
        'message': f'Hello, {name}!',
        'timestamp': datetime.now().isoformat()
    })

# Health check endpoint (useful for monitoring)
@app.route('/health')
def health():
    return jsonify({'status': 'healthy'}), 200

if __name__ == '__main__':
    # Run the Flask development server
    # 0.0.0.0 means listen on all network interfaces
    # port 5000 is the default Flask port
    app.run(host='0.0.0.0', port=5500, debug=False)