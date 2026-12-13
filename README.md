Task 1: Data Cleaning and Preprocessing

Project Overview

This project focuses on cleaning and preprocessing a customer personality dataset using Python and Pandas.

The objective is to improve data quality by handling missing values, checking duplicate records, standardizing categorical values, converting date columns, and preparing a cleaned dataset for further analysis.

Tools and Technologies

- Python
- Pandas
- VS Code
- CSV Dataset

Dataset Information

- Dataset: Customer Personality Analysis
- Total Records: 2,240
- Total Columns: 29

Data Cleaning Steps

1. Loaded the original dataset using Pandas.
2. Checked the dataset structure and column names.
3. Identified 24 missing values in the Income column.
4. Replaced missing Income values using the median.
5. Checked duplicate records. No duplicates were found.
6. Standardized Marital_Status by replacing Alone with Single.
7. Converted Dt_Customer into datetime format.
8. Standardized column names to lowercase.
9. Verified missing values and duplicate records after cleaning.
10. Exported the cleaned dataset into a new CSV file.

Final Results

- Missing values after cleaning: 0
- Duplicate records: 0
- Final dataset size: 2,240 rows × 29 columns
- Output file: Cleaned_Customer_Data.csv

Project Files

- data_cleaning.py – Python code for cleaning the dataset.
- Customer_Data.csv.csv – Original dataset.
- Cleaned_Customer_Data.csv – Cleaned dataset.

How to Run

1. Install Python.

2. Install Pandas using:
   
   "pip install pandas"

3. Run the Python script:
   
   "python data_cleaning.py"

Conclusion

The dataset was successfully cleaned and preprocessed using Python Pandas. The cleaned dataset is ready for further data analysis.