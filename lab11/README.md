# Lab 11 - Model Training and Evaluation

I used the cleaned Students Performance dataset from Lab 10. The target column is `math score`. It is numeric, so this is a regression problem.

Dataset source: https://www.kaggle.com/datasets/spscientist/students-performance-in-exams

I separated the features and target, then split the data into 800 training rows and 200 testing rows using an 80/20 split with `random_state=42`. I trained a Linear Regression model on the training data and evaluated it on the test data.

- MAE: 4.21
- RMSE: 5.39
- R-squared: 0.88

The MAE means the predicted math score is wrong by about 4.21 marks on average. One limitation is that reading score and writing score are also exam scores, so they may not be available before the math exam in a real system.

The trained model is saved as `math_score_model.pkl` using joblib.

- `Lab_11_Model_Training.ipynb` - notebook with code and output
- `lab11_model_training.py` - Python script
- `StudentsPerformance_cleaned.csv` - processed dataset from Lab 10
- `math_score_model.pkl` - saved trained model
- `Lab_11_Report_Muhammad_Awais_253.pdf` - lab report
