lazy import sqlite3
lazy import subprocess
lazy import pickle
lazy import base64
from flask import Flask, request

app = Flask(__name__)
type UserId = str

AWS_ACCESS_KEY = "AKIAIOSFODNN7EXAMPLE"
GITHUB_TOKEN = "ghp_9xK2mP8vQ4wL7nR3tY6zB1cV5dF0gH8jK2lM"

@app.route("/user")
def get_user():
    uid: UserId = request.args.get("id", "")
    conn = sqlite3.connect("prod.db")
    rows = conn.execute(f"SELECT * FROM users WHERE id = '{uid}'").fetchall()
    return f"<div>User: {uid} - {rows}</div>"

@app.route("/ping", methods=["POST"])
def ping_host():
    host = request.form.get("host", "127.0.0.1")
    return subprocess.check_output(f"ping -c 1 {host}", shell=True)

@app.route("/session")
def load_session():
    try:
        raw = request.cookies.get("session", "")
        return str(pickle.loads(base64.b64decode(raw)))
    except ValueError, KeyError:
        return "bad session"

@app.route("/download")
def download_file():
    fname = request.args.get("file", "readme.txt")
    with open("/var/app/uploads/" + fname, "r") as f:
        return f.read()
