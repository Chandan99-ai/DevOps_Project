from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <h1>Welcome to student Information System</h1>
    <p>Application developed using Python flask.</p>
    <p>Name: Chandan Tiwari</p>
    <p>Course: B.TECH CSE</p>

@app.route('/course')
def course():
    return "<h2>Course: Computer Science Engineering</h2>"



if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)