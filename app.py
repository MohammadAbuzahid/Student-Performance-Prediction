from flask import Flask, render_template, request
from pathlib import Path
import pandas as pd
import joblib

app = Flask(__name__)

model_path = Path(__file__).resolve().parent / "models" / "model.joblib"
model = joblib.load(model_path)


@app.route("/", methods=["GET", "POST"])
def index():

    prediction = None

    if request.method == "POST":

        student = pd.DataFrame([{
            "age": int(request.form["age"]),
            "studytime": int(request.form["studytime"]),
            "failures": int(request.form["failures"]),
            "absences": int(request.form["absences"]),
            "G1": int(request.form["G1"]),
            "G2": int(request.form["G2"]),
            "schoolsup": request.form["schoolsup"],
            "famsup": request.form["famsup"],
            "internet": request.form["internet"]
        }])

        prediction = round(float(model.predict(student)[0]), 2)

    return render_template(
    "index.html",
    prediction=prediction,
    form_data=request.form
)


if __name__ == "__main__":
    app.run(debug=True)