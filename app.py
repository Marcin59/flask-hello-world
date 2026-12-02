import base64
import hashlib
import os
import pickle
import sqlite3
import subprocess

from flask import Flask, jsonify, render_template_string, request, send_file

from config import ADMIN_PASSWORD, DB_PATH, SECRET_KEY

app = Flask(__name__)
app.secret_key = SECRET_KEY


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db()
    conn.execute(
        "CREATE TABLE IF NOT EXISTS users ("
        "id INTEGER PRIMARY KEY, username TEXT UNIQUE, email TEXT, password TEXT)"
    )
    digest = hashlib.md5(ADMIN_PASSWORD.encode()).hexdigest()
    conn.execute(
        "INSERT OR IGNORE INTO users (username, email, password) VALUES (?, ?, ?)",
        ("admin", "admin@example.com", digest),
    )
    conn.commit()
    conn.close()


@app.route("/")
def index():
    name = request.args.get("name", "World")
    return render_template_string("<h1>Hello, " + name + "!</h1>")


@app.route("/users")
def find_user():
    username = request.args.get("username", "")
    conn = get_db()
    query = "SELECT id, username, email FROM users WHERE username = '" + username + "'"
    rows = conn.execute(query).fetchall()
    conn.close()
    return jsonify([dict(row) for row in rows])


@app.route("/login", methods=["POST"])
def login():
    username = request.form.get("username", "")
    password = request.form.get("password", "")
    digest = hashlib.md5(password.encode()).hexdigest()
    conn = get_db()
    query = f"SELECT id FROM users WHERE username = '{username}' AND password = '{digest}'"
    row = conn.execute(query).fetchone()
    conn.close()
    if row is None:
        return jsonify({"ok": False}), 401
    return jsonify({"ok": True, "user_id": row["id"]})


@app.route("/ping")
def ping():
    host = request.args.get("host", "127.0.0.1")
    result = subprocess.run("ping -c 1 " + host, shell=True, capture_output=True, text=True)
    return "<pre>" + result.stdout + "</pre>"


@app.route("/files")
def download():
    name = request.args.get("name", "hello.txt")
    return send_file(os.path.join("files", name))


@app.route("/profile", methods=["POST"])
def load_profile():
    data = base64.b64decode(request.form["data"])
    profile = pickle.loads(data)
    return jsonify(profile)


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000, debug=True)
