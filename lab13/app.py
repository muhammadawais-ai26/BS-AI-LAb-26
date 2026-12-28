import joblib
import pandas as pd
from flask import Flask, render_template, request

app = Flask(__name__)
model = joblib.load("titanic_model.pkl")


@app.route("/", methods=["GET", "POST"])
def home():
    prediction = None
    error = None
    values = {}

    if request.method == "POST":
        values = request.form
        try:
            pclass = int(request.form["pclass"])
            age = float(request.form["age"])
            sibsp = int(request.form["sibsp"])
            parch = int(request.form["parch"])
            fare = float(request.form["fare"])

            if age < 0 or age > 100:
                error = "Age must be between 0 and 100."
            elif sibsp < 0 or parch < 0 or fare < 0:
                error = "Siblings/spouses, parents/children and fare cannot be negative."
            else:
                passenger = pd.DataFrame([{
                    "Pclass": pclass,
                    "Sex": request.form["sex"],
                    "Age": age,
                    "SibSp": sibsp,
                    "Parch": parch,
                    "Fare": fare,
                    "Embarked": request.form["embarked"]
                }])
                result = model.predict(passenger)[0]
                if result == 1:
                    prediction = "Survived"
                else:
                    prediction = "Did not survive"
        except ValueError:
            error = "Please enter numbers only in the number fields."

    return render_template("index.html", prediction=prediction, error=error, values=values)


if __name__ == "__main__":
    app.run(debug=True)
