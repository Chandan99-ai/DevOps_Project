from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "Welcome to DevOps Assignment!"

@app.route('/about')
def about():
    return "This is a Flask Web Application."

@app.route('/contact')
def contact():
    return "Contact Us - DevOps Project"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)