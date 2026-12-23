# Lab 10 - Data Exploration (EDA) and Pre-Processing

I used the same Students Performance in Exams dataset and the same target column, `math score`, as in Lab 9.

Dataset source: https://www.kaggle.com/datasets/spscientist/students-performance-in-exams

The dataset has 1000 rows and 8 columns. There are no missing values and no duplicate rows. The average math score is 66.09. Students who completed the test preparation course have a higher average math score than students who did not complete it.

For preprocessing, I copied the raw data, removed exact duplicates, handled missing score values with the median if present, kept the score columns as integers, and encoded the categorical columns with `get_dummies`. The processed file has 1000 rows and 15 columns. The raw CSV file was kept separate and unchanged.

## Files

- `Lab_10_EDA_Preprocessing.ipynb` - notebook with code, EDA output and plots
- `lab10_eda_preprocessing.py` - Python script
- `StudentsPerformance.csv` - raw dataset file
- `StudentsPerformance_cleaned.csv` - processed dataset file
- `math_score_histogram.png` - math score plot
- `test_preparation_math_average.png` - test preparation plot
- `preprocessing_log.txt` - preprocessing explanation
- `Lab_10_Report_Muhammad_Awais_253.pdf` - lab report
