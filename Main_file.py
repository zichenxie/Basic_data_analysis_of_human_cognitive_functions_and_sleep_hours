import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv('sleep_deprivation_dataset_detailed.csv')

print("Data head:")
print(df.head())
print("\nData info:")
print(df.info())

numerical_cols = ['Sleep_Hours', 'Sleep_Quality_Score', 
                    'Daytime_Sleepiness', 'Stroop_Task_Reaction_Time', 
                   'N_Back_Accuracy', 'Emotion_Regulation_Score', 
                   'PVT_Reaction_Time', 'Age', 'BMI', 'Caffeine_Intake', 
                   'Physical_Activity_Level', 'Stress_Level']

#A loop that iterates through each numerical column, calculates key statistics, and prints them out.
print("\nStatistical Summary:")
for col in numerical_cols:
    print(col)

    if col in df.columns and pd.api.types.is_numeric_dtype(df[col]):

        mean_val = np.mean(df[col])
        min_val = np.min(df[col])
        max_val = np.max(df[col])
        std_dev = np.std(df[col])

        print(f"Mean: {mean_val:.2f}")
        print(f"Min: {min_val:.2f}")
        print(f"Max: {max_val:.2f}")
        print(f"Standard Deviation: {std_dev:.2f}")

        
       #For each column in the numerical columns list, a histogram is generated and saved as a PNG file.
        plt.figure(figsize=(10, 6))
        plt.hist(df[col], bins=20, color='skyblue', edgecolor='black')
        plt.title(f'Histogram of {col}')
        plt.xlabel(col)
        plt.ylabel('Frequency')
        plt.grid(axis='y', alpha=0.75)
        plt.savefig(f'histogram_{col}.png')
        plt.close()