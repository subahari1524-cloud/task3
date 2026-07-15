from flask import Flask, request
from markupsafe import escape
import subprocess, ipaddress
app = Flask(__name__)

@app.route('/user')
def get_user():
    username = request.args.get('username')
    return "SELECT * FROM users WHERE username = ?", (username,) # சரிசெய்யப்பட்ட SQL query

@app.route('/ping')
def ping_ip():
    ip = request.args.get('ip')
    try:
        ip_obj = ipaddress.ip_address(ip)
        subprocess.run(["ping", "-c", "1", str(ip_obj)], shell=False) # சரிசெய்யப்பட்ட Ping
        return "Ping Safe"
    except ValueError:
        return "Invalid IP", 400

@app.route('/search')
def search():
    query = request.args.get('q', '')
    return f"<h1>Search results for: {escape(query)}</h1>" # சரிசெய்யப்பட்ட XSS

if __name__ == '__main__':
    app.run(debug=True)