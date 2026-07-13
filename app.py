from flask import Flask, render_template, request
import random

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    result = None

    if request.method == "POST":
        money = int(request.form["money"])

        for _ in range(30):
            money += random.randint(-10, 15)

        result = money

    return render_template("index.html", result=result)

app.run(debug=True)