import pandas as pd
import numpy as np
employee_table = {
    'Employee_ID' : ['E-1', 'E-2', 'E-3', 'E-4', 'E-5', 'E-6'],
    'Manager_ID' : ['M-1', 'M-2', 'M-2', 'M-2', 'M-1', 'M-3'],
    'Emp_Salary' : [25000, 22000, 30000, 32000, 40000, 37000],
    'Mng_Salary' : [48000, 52000, 52000, 52000, 48000, 45000],
    'Department' : ['Mern', 'AIML', 'Python', 'Data-Eng', 'Python', 'BD'],
}

df = pd.DataFrame(employee_table)

## Q.1) Employees earning more than their manager.



# Q.2) Departments where this occurs most frequently.
'''res = df.groupby(['Department']).size().tail(1)
print(res)'''

# Q3) Average salary difference
'''avg_salary = df['Emp_Salary'] - df['Emp_Salary'].mean()
df['Avg_Difference'] = avg_salary
print(df)'''

# 4) TOP 5 Employees with highest Salaray
'''sorted_salary = df.sort_values(by='Emp_Salary', ascending=False)

print(sorted_salary.head())'''


attendance = {
    "Employee_ID": [
        101, 101, 101, 
        102, 102, 102, 
        103, 103, 103,
        104, 104, 104,
        105, 105, 105
    ],
    "Date": [
        "2026-07-01", "2026-07-02", "2026-07-03",
        "2026-07-01", "2026-07-02", "2026-07-03",
        "2026-07-01", "2026-07-02", "2026-07-03",
        "2026-07-01", "2026-07-02", "2026-07-03",
        "2026-07-01", "2026-07-02", "2026-07-03"
    ],
    "Status": [
        "Present", "Present", "Absent",
        "Present", np.nan, "Absent", 
        np.nan, "Present", "Present", 
        "Present", "Present", "Present", 
        "Absent", np.nan, "Present"
    ]
}

dfa = pd.DataFrame(attendance)
#print(dfa)

# Q.2.1) Replace missing values with "Unknown"
#print(dfa.replace(np.nan, 'Unknown'))

# Q.2.2) Count missing entries for each employee.
res = dfa['Status'].isna().groupby(dfa['Employee_ID']).sum()
#print(res)

## Q.2.3) Find employees having 5+ missing records.
'''result = dfa['Status'].isna().groupby(dfa['Employee_ID']).sum()
em = result[result >= 5]
print(em)'''

## Q.2.4) Calculate attendance percentage ignoring Unknown

data = {
    'Emp_ID' : ['E-1', 'E-2', 'E-3', 'E-4', 'E-5'],
    'January' : [20, 10, 50, 12, 70],
    'February' : [12,32,45,65,43],
    'March' : [34,54,33,78,12],
    'April' : [45,65,32,65,64]
}
dfd = pd.DataFrame(data)

# Q.4.1) Convert 
result = dfd.melt(id_vars="Emp_ID", var_name="Month", value_name="Sales")
print(result)

# Q.4.2) Find Highest Sales Month
result['total_sales_per_month'] = result.groupby('Month')['Sales'].transform('sum')

print(result.sort_values(by='total_sales_per_month').tail(1))




















