from flask import Flask, request
import os
app = Flask(__name__)

@app.route('/user')
def get_user():
    username = request.args.get('username')
    return f"SELECT * FROM users WHERE username = '{username}'" # SQLi குறைபாடு

@app.route('/ping')
def ping_ip():
    ip = request.args.get('ip')
    os.system(f"ping -c 1 {ip}") # Command Injection குறைபாடு
    return "Ping Initiated"

@app.route('/search')
def search():
    query = request.args.get('q', '')
    return f"<h1>Search results for: {query}</h1>" # XSS குறைபாடு

if __name__ == '__main__':
    app.run(debug=True)