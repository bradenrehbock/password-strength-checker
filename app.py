from flask import Flask, render_template, request, redirect, url_for, session
from checker import password_strength

app = Flask(__name__)
app.secret_key = "your-secret-key-here"

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        password = request.form.get("password", "")
        score, label, warnings = password_strength(password)

        session["score"] = score
        session["label"] = label
        session["warnings"] = warnings

        return redirect(url_for("home"))

    score = session.pop("score", 0)
    label = session.pop("label", "Neutral")
    warnings = session.pop("warnings", [])

    return render_template("index.html", score=score, label=label, warnings=warnings)

if __name__ == "__main__":
    app.run(debug=True)