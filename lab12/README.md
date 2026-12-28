# Lab 12 - Flask Web App

I made a simple Flask web page for the Linear Regression model I trained in Lab 11. The dataset is the same Students Performance dataset from Lab 9 and Lab 10, and the target is math score.

Dataset source: https://www.kaggle.com/datasets/spscientist/students-performance-in-exams

The app loads math_score_model.pkl with joblib when it starts. The page takes gender, race/ethnicity, parental level of education, lunch, test preparation course, reading score and writing score. When the Predict button is clicked, the app converts these values into the same 14 encoded features the model was trained on, calls model.predict() and shows the predicted math score. If a score is outside 0 to 100, the app shows an error message.

To run the app:

pip install -r requirements.txt
python app.py

Then open http://127.0.0.1:5000 in the browser.

Files in this folder: app.py, templates/index.html, requirements.txt, ai_agent_prompt.txt, math_score_model.pkl, StudentsPerformance_cleaned.csv, test_results.txt and the report PDF with screenshots.
