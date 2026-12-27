employees = [
    {"id": 101, "name": "Prince", "age": 27,
     "salary": 85000, "department": "Engineering"},
    {"id": 102, "name": "Rahul", "age": 29,
     "salary": 75000, "department": "HR"},
    {"id": 103, "name": "Amit", "age": 30,
     "salary": 95000, "department": "Engineering"},
    {"id": 104, "name": "Vikas", "age": 26,
     "salary": 65000, "department": "Finance"},
    {"id": 105, "name": "Sandeep", "age": 31,
     "salary": 110000, "department": "Engineering"},
    {"id": 106, "name": "Aman", "age": 28,
     "salary": 90000, "department": "HR"}
]

##===============Print all employees using a for loop.==========
for emp in employees:
    print(emp)

##==============2. Print employees with their serial numbers using enumerate().====
for serial,emp in enumerate(employees):
    print(serial,emp)

##============3. Create a list of employee names using list comprehension.==========
emp_names = [
    emp["name"]
    for emp in employees
]
print(emp_names)

##==================4. Find Engineering employees using list comprehension.=========
enginerring_emp = [
    emp
    for emp in employees
    if emp['department'] == "Engineering"
]
print(enginerring_emp)

##===================5. Find employees earning more than ₹80,000.===========
high_salary_emp = [
    emp
    for emp in employees
    if emp['salary'] > 80000
]

##==================6. Create a dictionary mapping employee IDs to names.===
emp_details = {
    emp["id"] : emp["name"]
    for emp in employees
}
print(emp_details)

##====================7. Create a dictionary containing only employees earning above ₹80,000.=====
emp_high_sal = {
    emp["name"] : emp["salary"]
    for emp in employees
    if emp["salary"] > 80000
}
print(emp_high_sal)

##================8. Generate a set of unique departments.============
unique_department = {
    emp["department"]
    for emp in employees
}
print(unique_department)

##==================9. Calculate total salary using a loop.===========
total_salary = 0
for emp in employees:
    total_salary += emp['salary']

print(f"Total Salry: {total_salary}")

##===================10. Calculate total salary using sum() and a generator expression.==========
total_salary_sum = sum(
    emp['salary']
    for emp in employees
)
print(f"Total Salry Using Sum: {total_salary_sum}")

##====================11. Use zip() to combine employee names and salaries.=========
##We already have employee_name and now fetching emp salary list
emp_salary = [
    emp['salary']
    for emp in employees
]
print("===========practice of zip==============")
##now combining them using zip
for name, salary in zip(emp_names, emp_salary):
    print(f"{name}:{salary}")

##=======================Find the highest-paid employee using max() and key.==============
highest_paid_emp = max(employees, key=lambda emp: emp["salary"])
print(highest_paid_emp)

##=====================Create a department-wise average salary dictionary using dictionary comprehension.=================
departments = {
    emp["department"] for emp in employees
}

avg_salary = {}

for department in departments:
    salaries = (
        emp.get("salary", 0)
        for emp in employees
        if emp["department"] == department
    )
    salary_list = list(salaries)

    avg_salary[department] = round((
        sum(salary_list) / len(salary_list)
        if salary_list else 0
    ), 2)

print(avg_salary)

##=================highest salary===========
highest = max(employees, key=lambda emp:emp["salary"]);
second_highest = {}
for emp in employees:
    if emp['salary'] < highest['salary'] and second_highest.get('salary', 0) <  emp['salary']:
        second_highest = emp

print("========second highest", second_highest)

##fetching the employee salry whose salary is greater than avg salary;
avg_emp_salary = sum(
    emp['salary']
    for emp in employees
) / len(employees)
emp_sal_greater = [
    emp
    for emp in employees
    if emp['salary'] > avg_emp_salary
]
print("avg emp salary ====== ", avg_emp_salary)
print("Employess whose salary is max than avg emp salary ====== ", emp_sal_greater)


##===================Create a dictionary containing department names as keys and lists of employee names as values.====
dep_emp_dict = {
    emp['department']:[
        empl['name']
        for empl in employees
        if empl['department'] == emp['department']
    ]
    for emp in employees
}
print(dep_emp_dict)