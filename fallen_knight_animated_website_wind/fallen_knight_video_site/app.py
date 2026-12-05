import os
from flask import Flask, render_template, request, redirect, url_for, session, flash

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "development-only-change-this")
app.config.update(
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax",
    SESSION_COOKIE_SECURE=os.environ.get("COOKIE_SECURE", "0") == "1",
)

@app.route("/")
def home():
    if not os.environ.get("SITE_PASSWORD"):
        return render_template("setup.html")
    if not session.get("unlocked"):
        return redirect(url_for("login"))
    return render_template("index.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if not os.environ.get("SITE_PASSWORD"):
        return render_template("setup.html")
    if request.method == "POST":
        if request.form.get("password", "") == os.environ["SITE_PASSWORD"]:
            session["unlocked"] = True
            return redirect(url_for("home"))
        flash("That key doesn't open the gate. Try again.")
    return render_template("login.html")

@app.route("/logout", methods=["POST"])
def logout():
    session.clear()
    return redirect(url_for("login"))

if __name__ == "__main__":
    app.run(debug=True)
