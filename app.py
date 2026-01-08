from flask import Flask, render_template, request, redirect, url_for, jsonify

app = Flask(__name__)

@app.route("/", methods=["GET"])
def login_page():
    return render_template("login.html")

@app.route("/login", methods=["POST"])
def login():
    data = request.form
    login = data.get("login")
    password = data.get("password")

    if not login or not password:
        return jsonify({"success": False, "message": "Login ou mot de passe obligatoire"}), 400

    if login == "admin" and password == "1234":
        return jsonify({"success": True}), 200

    return jsonify({"success": False, "message": "Mot de passe invalide"}), 401

@app.route("/home")
def home():
    return render_template("home.html")

if __name__ == "__main__":
    app.run(debug=True)
