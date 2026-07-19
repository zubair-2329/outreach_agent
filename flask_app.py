from flask import Flask, render_template, request
from pipeline import run_pipeline

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():

    companies = []

    if request.method == "POST":

        industry = request.form.get("industry")

        if industry:
            companies = run_pipeline(industry)

    return render_template(
        "index.html",
        companies=companies
    )


if __name__ == "__main__":
    app.run(debug=True)