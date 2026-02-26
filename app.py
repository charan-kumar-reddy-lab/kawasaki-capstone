from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/services")
def services():
    return render_template("services.html")

@app.route("/bikes")
def bikes():
    return render_template("bikes.html")

@app.route("/ninja_300")
def ninja_300():
    return render_template("ninja300.html")

@app.route("/ninja_z900")
def ninja_z900():
    return render_template("nz900.html")

@app.route("/ninja_zx10r")
def ninja_zx10r():
    return render_template("nzx10r.html")

@app.route("/ninja_klx")
def ninja_klx():
    return render_template("klx230.html")

@app.route("/testdrive")
def testdrive():
    return render_template("testdrive.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        # dummy login logic
        return redirect(url_for("home"))
    return render_template("login.html")

@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        # dummy signup logic
        return redirect(url_for("login"))
    return render_template("signup.html")

import os

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
