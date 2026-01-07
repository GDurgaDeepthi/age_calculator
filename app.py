from flask import Flask, render_template, request
from datetime import date

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    years = months = days = None
    if request.method == "POST":
        dob = request.form["dob"]
        y, m, d = map(int, dob.split("-"))
        birth = date(y, m, d)
        today = date.today()

        years = today.year - birth.year
        months = today.month - birth.month
        days = today.day - birth.day

        if days < 0:
            months -= 1
            days += 30
        if months < 0:
            years -= 1
            months += 12

    return render_template("index.html", years=years, months=months, days=days)

if __name__ == "__main__":
    app.run()
