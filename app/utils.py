# utils.py
import pandas as pd
# at each columns we have symptoms and at each row we have a disease, this function returns just symptoms , not disease name as it is in last column.
def load_symptom_list(training_file):
    df = pd.read_csv(training_file)
    symptom_list = list(df.columns[:-1])  # Exclude the 'Disease' column
    return symptom_list
