from flask import Flask, request

app = Flask(__name__)

@app.route('/greet')
def greet():
    # Vulnerability: No input validation
    user_name = request.args.get('name')
    return "Hello " + user_name 

if __name__ == "__main__":
    # Vulnerability: debug=True is risky for production
    app.run(debug=True)