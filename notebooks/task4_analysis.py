#!/usr/bin/env python
# coding: utf-8

# # Week 1 Assessment - Task 4
# ## Git, Terminal and Jupyter Notebook
# 
# This notebook demonstrates Python data analysis and Jupyter operations.  

# In[1]:


# Week 1 Assessment - Task 4
# Git, Terminal and Jupyter Notebook

import timeit

# Employee list
employees = [
    "Arun", "Priya", "Rahul", "Divya",
    "Karthik", "Meena", "Suresh", "Anitha"
]

# Total employees
print("Total employees:", len(employees))

# Employee names
print("\nEmployee names:")
for name in employees:
    print(name)

# List comprehension
employee_names = [name for name in employees]
print("\nList comprehension:", employee_names)

# Execution time
execution_time = timeit.timeit(
    lambda: [name for name in employees],
    number=1000
)

print("\nExecution time:", execution_time)

print("\nTask 4 completed successfully!")


# In[ ]:




