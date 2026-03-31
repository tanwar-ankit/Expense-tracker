import csv
from flask import Flask, request, render_template, redirect, url_for

app = Flask(__name__)
FILENAME = "expense.csv"

# HOME PAGE — shows the form and the table
@app.route("/")
def index():
    expenses = []
    try:
        with open(FILENAME, mode="r", newline="") as file:
            reader = csv.reader(file)
            for row in reader:
                if row:
                    expenses.append(row)
    except FileNotFoundError:
        pass
    return render_template("index.html", expenses=expenses)

# ADD EXPENSE — receives form data and saves to CSV
@app.route("/add", methods=["POST"])
def add_expense():
    date = request.form["date"]
    exp_name = request.form["exp_name"]
    exp_description = request.form["exp_description"]
    amount = request.form["amount"]

    with open(FILENAME, mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, exp_name, exp_description, amount])

    return redirect(url_for("index"))  # go back to homepage after saving

if __name__ == "__main__":
    app.run(debug=True)