import csv

# 1. Read employee data from CSV
with open("employees.csv", "r") as file:
    employees = list(csv.DictReader(file))

# 2. Function using default arguments, *args and **kwargs
def bonus(salary, rate=0.1, *extras, **options):
    result = salary * rate + sum(extras)

    if "cap" in options:
        result = min(result, options["cap"])

    return result

# 3. Custom exception
class InvalidSalaryError(Exception):
    pass

# 4. Employee class
class Employee:
    def __init__(self, name, salary):
        if salary < 0:
            raise InvalidSalaryError(
                f"Invalid salary: {salary}"
            )

        self.name = name
        self.salary = salary

    def annual_salary(self):
        return self.salary * 12

    def get_details(self):
        return f"Name: {self.name}, Salary: {self.salary}"

# 5. Manager inheritance
class Manager(Employee):
    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size

    def get_details(self):
        return (
            f"{super().get_details()}, "
            f"Team Size: {self.team_size}"
        )

# 6. List comprehension
above_50000 = [
    emp["name"]
    for emp in employees
    if int(emp["salary"]) > 50000
]

print("Above 50000:", above_50000)

# 7. Map and lambda: Add 10% raise
raised_salaries = list(
    map(
        lambda emp: round(int(emp["salary"]) * 1.10,2),
        employees
    )
)

print("Salaries after 10% raise:", raised_salaries)

# 8. Filter Chennai employees
chennai_employees = list(
    filter(
        lambda emp: emp["city"] == "Chennai",
        employees
    )
)

print(
    "Chennai:",
    [emp["name"] for emp in chennai_employees]
)

# 9. For loop with continue and break
print("\nLoop processing:")

for emp in employees:
    salary = int(emp["salary"])

    if salary == 0:
        continue

    if salary > 85000:
        break

    print("Processed:", emp["name"])

# 10. Test bonus function
print("\nBonus:", bonus(30000, 0.1, 500, cap=4000))

# 11. Test Employee class
employee = Employee("Arun", 30000)

print("\nEmployee details:", employee.get_details())
print("Annual salary:", employee.annual_salary())

# 12. Test Manager class
manager = Manager("Priya", 45000, 5)

print("\nManager details:", manager.get_details())

# 13. Exception handling with try, except and finally
try:
    invalid_employee = Employee("Test", -500)

except InvalidSalaryError as error:
    print("\nError:", error)

finally:
    print("Transaction finished")