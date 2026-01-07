from flask import Flask, render_template, request
from datetime import date
import calendar

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    years = months = days = None

    if request.method == "POST":
        dob = request.form.get("dob")
        y, m, d = map(int, dob.split("-"))
        birth_date = date(y, m, d)
        today = date.today()

        years = today.year - birth_date.year
        months = today.month - birth_date.month
        days = today.day - birth_date.day

        if days < 0:
            months -= 1
            if today.month == 1:
                prev_month = 12
                prev_year = today.year - 1
            else:
                prev_month = today.month - 1
                prev_year = today.year
            days += calendar.monthrange(prev_year, prev_month)[1]

        if months < 0:
            years -= 1
            months += 12

    return render_template("index.html", years=years, months=months, days=days)

if __name__ == "__main__":
    app.run(debug=True)
