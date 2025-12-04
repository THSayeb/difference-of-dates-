from flask import Flask, render_template, request
from datetime import datetime

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    diff_days = None

    if request.method == "POST":
        date1 = request.form["date1"]
        date2 = request.form["date2"]

        d1 = datetime.strptime(date1, "%Y-%m-%d")
        d2 = datetime.strptime(date2, "%Y-%m-%d")

        diff = abs((d2 - d1).days)
        diff_days = diff

    return render_template("index.html", diff=diff_days)

if __name__ == "__main__":
    app.run(debug=True)
