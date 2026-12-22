
import numpy as np
import pandas as pd

# ==================================
# PART 1: NUMPY
# ==================================

print("========== NUMPY ANALYSIS ==========")

# Create marks array (4 students, 3 subjects)
marks = np.array([
    [80, 75, 90],
    [65, 70, 85],
    [90, 88, 95],
    [72, 80, 78]
])

# Array shape
print("\nShape:", marks.shape)

# Average marks of each student
print("\nStudent averages:", marks.mean(axis=1))

# Average marks of each subject
print("\nSubject averages:", marks.mean(axis=0))

# Add 5 bonus marks using broadcasting
print("\nMarks after adding 5:")
print(marks + 5)

# Weighted scores using np.dot()
weights = np.array([0.3, 0.3, 0.4])
weighted_scores = np.dot(marks, weights)

print("\nWeighted scores:", weighted_scores)


# ==================================
# PART 2: PANDAS
# ==================================

print("\n========== PANDAS ANALYSIS ==========")

# Load employee CSV file
df = pd.read_csv("data/employees.csv")

# Display first five rows
print("\nFirst five rows:")
print(df.head())

# Dataset information
print("\nDataset information:")
df.info()

# Statistical summary
print("\nStatistical description:")
print(df.describe())

# Select rows using loc
print("\nUsing loc:")
print(df.loc[0:2, ["name", "salary"]])

# Select rows using iloc
print("\nUsing iloc:")
print(df.iloc[0:3, 0:3])

# Filter employees earning above 50000
print("\nEmployees earning above 50000:")
print(df[df["salary"] > 50000])

# Filter IT department employees
print("\nIT Department employees:")
print(df[df["department"] == "IT"])

print("\nAnalysis completed successfully!")


# ==================================
# PART 3: DATA CLEANING
# ==================================

print("\n========== DATA CLEANING ==========")

# Create a copy of employee data
clean_df = df.copy()

# Add two missing salary values
clean_df.loc[1, "salary"] = np.nan
clean_df.loc[3, "salary"] = np.nan

# Add one duplicate employee row
clean_df = pd.concat(
    [clean_df, clean_df.iloc[[0]]],
    ignore_index=True
)

print("\nData before cleaning:")
print(clean_df)

# Fill missing salaries with median
median_salary = clean_df["salary"].median()
clean_df["salary"] = clean_df["salary"].fillna(median_salary)

# Remove duplicate rows
clean_df = clean_df.drop_duplicates()

# Correct data types
clean_df["id"] = clean_df["id"].astype(int)
clean_df["salary"] = clean_df["salary"].astype(int)

print("\nData after cleaning:")
print(clean_df)

print("\nMissing values:")
print(clean_df.isnull().sum())

print("\nDuplicate rows:", clean_df.duplicated().sum())

# Save cleaned data
clean_df.to_csv("reports/cleaned_employees.csv", index=False)

print("\nCleaned data saved successfully!")


# ==================================
# PART 4: GROUPBY ANALYSIS
# ==================================

print("\n========== DEPARTMENT ANALYSIS ==========")

department_summary = clean_df.groupby("department").agg(
    headcount=("id", "count"),
    average_salary=("salary", "mean"),
    maximum_salary=("salary", "max")
)

print("\nDepartment Summary:")
print(department_summary)

# Create departments file
departments = pd.DataFrame({
    "department": ["Sales", "HR", "IT", "Finance", "Marketing"]
})

departments.to_csv("data/departments.csv", index=False)

print("\nDepartments file created successfully!")

# Find departments with no employees
empty_departments = departments[
    ~departments["department"].isin(clean_df["department"])
]

print("\nDepartments with no employees:")
print(empty_departments)


# ==================================
# PART 5: MERGING DATA
# ==================================

print("\n========== MERGE OPERATIONS ==========")

# Inner merge
inner_merge = pd.merge(
    clean_df,
    departments,
    on="department",
    how="inner"
)

print("\nInner Merge:")
print(inner_merge)

# Left merge
left_merge = pd.merge(
    clean_df,
    departments,
    on="department",
    how="left"
)

print("\nLeft Merge:")
print(left_merge)

# Outer merge
outer_merge = pd.merge(
    clean_df,
    departments,
    on="department",
    how="outer"
)

print("\nOuter Merge:")
print(outer_merge)

# Save merge results
inner_merge.to_csv("reports/inner_merge.csv", index=False)
left_merge.to_csv("reports/left_merge.csv", index=False)
outer_merge.to_csv("reports/outer_merge.csv", index=False)

print("\nAll merge files saved successfully!")


# ==================================
# PART 6: DATA VISUALISATIONS
# ==================================

import matplotlib.pyplot as plt

print("\n========== DATA VISUALISATIONS ==========")

# 1. Bar Chart - Average salary by department
avg_salary = clean_df.groupby("department")["salary"].mean()

plt.figure()
avg_salary.plot(kind="bar", legend=True)
plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")
plt.tight_layout()
plt.savefig("reports/bar_chart.png")
plt.close()

# 2. Histogram - Salary distribution
plt.figure()
plt.hist(clean_df["salary"], bins=5, edgecolor="black")
plt.title("Employee Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("reports/histogram.png")
plt.close()

# 3. Scatter Plot - Employee ID vs Salary
plt.figure()
plt.scatter(clean_df["id"], clean_df["salary"], label="Employees")
plt.title("Employee ID vs Salary")
plt.xlabel("Employee ID")
plt.ylabel("Salary")
plt.legend()
plt.tight_layout()
plt.savefig("reports/scatter_plot.png")
plt.close()

# 4. Line Chart - Salary by Employee
sorted_df = clean_df.sort_values("id")

plt.figure()
plt.plot(
    sorted_df["name"],
    sorted_df["salary"],
    marker="o",
    label="Salary"
)
plt.title("Salary by Employee")
plt.xlabel("Employee Name")
plt.ylabel("Salary")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("reports/line_chart.png")
plt.close()

# 5. Box Plot - Salary distribution
plt.figure()
plt.boxplot(clean_df["salary"])
plt.title("Employee Salary Box Plot")
plt.ylabel("Salary")
plt.tight_layout()
plt.savefig("reports/box_plot.png")
plt.close()

print("\nAll five charts saved successfully!")

# Insights
print("\n========== CHART INSIGHTS ==========")
print("1. Bar Chart: Finance has the highest average salary.")
print("2. Histogram: Salaries are spread across different ranges.")
print("3. Scatter Plot: Employee salaries vary by employee ID.")
print("4. Line Chart: Karthik has the highest salary.")
print("5. Box Plot: Shows the spread and median of employee salaries.")
