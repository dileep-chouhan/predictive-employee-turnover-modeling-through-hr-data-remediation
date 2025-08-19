import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
# --- 1. Synthetic Data Generation ---
np.random.seed(42) # for reproducibility
# Generate synthetic HR data
num_employees = 500
data = {
    'EmployeeID': range(1, num_employees + 1),
    'Age': np.random.randint(20, 65, size=num_employees),
    'Department': np.random.choice(['Sales', 'Marketing', 'Engineering', 'HR', 'Finance'], size=num_employees),
    'YearsOfExperience': np.random.randint(0, 30, size=num_employees),
    'Salary': np.random.randint(40000, 150000, size=num_employees),
    'JobSatisfaction': np.random.randint(1, 6, size=num_employees), # Scale of 1-5
    'WorkLifeBalance': np.random.randint(1, 6, size=num_employees), # Scale of 1-5
    'LeftCompany': np.random.choice([0, 1], size=num_employees, p=[0.8, 0.2]) # 0: Stayed, 1: Left
}
df = pd.DataFrame(data)
# --- 2. Data Cleaning and Preparation ---
#Handle missing data (although our synthetic data doesn't have any)
#df.dropna(inplace=True) #Example: remove rows with missing values.  Consider imputation for real-world data.
#Standardize Salary
df['Salary'] = (df['Salary'] - df['Salary'].mean()) / df['Salary'].std()
#Convert categorical features to numerical using one-hot encoding
df = pd.get_dummies(df, columns=['Department'], prefix=['Dept'])
# --- 3. Analysis ---
#Explore the relationship between features and employee turnover
correlation_matrix = df.corr()
turnover_correlations = correlation_matrix['LeftCompany'].sort_values(ascending=False)
# --- 4. Visualization ---
plt.figure(figsize=(12, 8))
sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', fmt=".2f")
plt.title('Correlation Matrix of HR Data')
plt.tight_layout()
plt.savefig('correlation_matrix.png')
print("Plot saved to correlation_matrix.png")
plt.figure(figsize=(10,6))
sns.barplot(x='Department', y='LeftCompany', data=pd.DataFrame(data), estimator=lambda x: sum(x==1)*100/len(x))
plt.ylabel("Percentage of Employees who Left")
plt.title("Turnover Rate by Department")
plt.tight_layout()
plt.savefig("turnover_by_department.png")
print("Plot saved to turnover_by_department.png")
# --- 5. (Optional) Predictive Modeling (Not explicitly required but shown as an example) ---
#This section would typically involve splitting the data into training and testing sets,
#selecting a suitable model (e.g., logistic regression, random forest), training the model,
#and evaluating its performance.  This is omitted for brevity.
print("Data cleaning and analysis completed.")