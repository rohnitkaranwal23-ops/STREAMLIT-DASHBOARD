import pandas as pd 
import numpy as np 
import matplotlib.pyplot as plt 
import seaborn as sns
import streamlit as st
# now loading the csv file 
df=pd.read_csv(r"C:\Users\xcrev\OneDrive\Desktop\DRDO_DASHBOARD\drdo_hr_dataset_50.csv")
print("Data loaded successfully!")
print(df.head())
print(df.info())
#plot 1 departments of drdo 
sns.set_theme(style="whitegrid")
plt.figure(figsize=(10, 6))

dept_counts = df['Department'].value_counts()

sns.barplot(x=dept_counts.index, y=dept_counts.values, palette='viridis')

plt.title('Employees per Department', fontsize=14)
plt.xlabel('Department')
plt.ylabel('Number of Staff')

plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('plot_1_dept.png')
print("Graph 1 saved as plot_1_dept.png")


#gender 

gender_counts = df['Gender'].value_counts()


plt.figure(figsize=(8, 8))

colors = sns.color_palette('pastel')[0:len(gender_counts)]
plt.pie(gender_counts.values, 
        labels=gender_counts.index, 
        colors=colors, 
        autopct='%.1f%%',  
        )        


plt.title('Gender Distribution', fontsize=16)
plt.tight_layout()
plt.savefig('plot_2_gender.png')
print("Graph 2 saved as plot_2_gender.png")

#spread of employess 

plt.figure(figsize=(10, 6))
sns.histplot(df['Years_of_Experience'], 
             bins=8,         
             kde=True,       
             color='purple', 
             edgecolor='black')
plt.title('Spread of Employee Experience', fontsize=16)
plt.xlabel('Years of Experience')
plt.ylabel('Number of Employees')

plt.tight_layout()
plt.savefig('plot_3_experience.png')
print("Graph 3 saved as plot_3_experience.png")

