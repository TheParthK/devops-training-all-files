from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello():
    return "Hello from Docker!"

@app.route('/api/message')
def message():
    return {"status": "success", "message": "This is running in a container!"}

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)