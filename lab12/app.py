import joblib
import pandas as pd
from flask import Flask, render_template, request

app = Flask(__name__)
model = joblib.load("math_score_model.pkl")

feature_columns = [
    "reading score",
    "writing score",
    "gender_male",
    "race/ethnicity_group B",
    "race/ethnicity_group C",
    "race/ethnicity_group D",
    "race/ethnicity_group E",
    "parental level of education_bachelor's degree",
    "parental level of education_high school",
    "parental level of education_master's degree",
    "parental level of education_some college",
    "parental level of education_some high school",
    "lunch_standard",
    "test preparation course_none",
]


@app.route("/", methods=["GET", "POST"])
def home():
    prediction = None
    error = None
    values = {}

    if request.method == "POST":
        values = request.form
        try:
            reading = float(request.form["reading_score"])
            writing = float(request.form["writing_score"])

            if reading < 0 or reading > 100 or writing < 0 or writing > 100:
                error = "Reading and writing scores must be between 0 and 100."
            else:
                row = {column: 0 for column in feature_columns}
                row["reading score"] = reading
                row["writing score"] = writing

                gender = request.form["gender"]
                race = request.form["race"]
                education = request.form["education"]
                lunch = request.form["lunch"]
                preparation = request.form["preparation"]

                if gender == "male":
                    row["gender_male"] = 1
                if race != "group A":
                    row["race/ethnicity_" + race] = 1
                if education != "associate's degree":
                    row["parental level of education_" + education] = 1
                if lunch == "standard":
                    row["lunch_standard"] = 1
                if preparation == "none":
                    row["test preparation course_none"] = 1

                data = pd.DataFrame([row], columns=feature_columns)
                result = model.predict(data)[0]
                prediction = round(float(result), 2)
        except ValueError:
            error = "Please enter numbers only in the score fields."

    return render_template("index.html", prediction=prediction, error=error, values=values)


if __name__ == "__main__":
    app.run(debug=True)
