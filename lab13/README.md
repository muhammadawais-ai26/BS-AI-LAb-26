# Lab 13 - Titanic Survival Prediction

This lab revises the full machine learning workflow from Lab 9 to Lab 12 using the Titanic dataset. The target column is Survived, where 1 means the passenger survived and 0 means the passenger did not survive.

Dataset source: Kaggle Titanic competition train.csv - https://www.kaggle.com/competitions/titanic/data

I selected Pclass, Sex, Age, SibSp, Parch, Fare and Embarked as features. PassengerId, Name, Ticket and Cabin were not used. Missing Age and Fare values are filled with the median and missing Embarked values with the most common value, inside a pipeline so the preprocessing is fitted on the training data only. Sex and Embarked are one-hot encoded.

The data was split 80/20 with test_size=0.2, random_state=42 and stratify=y. Four models were trained on the same split: Logistic Regression, Decision Tree, Random Forest and SVM. Decision Tree, Random Forest and SVM all reached 0.8156 test accuracy, so I selected the Decision Tree pipeline because it is simple to explain. The full pipeline is saved as titanic_model.pkl.

The Flask app loads titanic_model.pkl and takes passenger details from a form to show a survival prediction. To run it:

pip install -r requirements.txt
python app.py

Then open http://127.0.0.1:5000 in the browser.

Files in this folder: Lab_13_Titanic.ipynb, lab13_titanic.py, train.csv, titanic_model.pkl, app.py, templates/index.html, requirements.txt, test_results.txt, README.md and the report PDF with screenshots.
