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
     "salary": 110000, "department": "Engineering"}
]

##=======================Return the employee matching the ID. Return None if not found.================
def get_employee_by_id(employees, employee_id):
    for emp in employees:
        if emp['id'] == employee_id:
            return emp
    
    return None

print(get_employee_by_id(employees, 109))

##=====================Return all employees belonging to a department.===================
def get_employees_by_department(employees, department):
    return [
        emp
        for emp in employees
        if emp['department'] == department
    ]

print(get_employees_by_department(employees, 'Engineering'))

##========================Return average salary. Handle an empty list.===================
def calculate_average_salary(employees):
    if not employees:
        return 0
    
    return sum(
        emp['salary']
        for emp in employees
    ) / len(employees)

print(calculate_average_salary(employees))

##========================Return the highest-paid employee.================
def get_highest_paid_employee(employees):
    if not employees:
        return 0
    return max(employees, key=lambda emp:emp['salary'])

print(get_highest_paid_employee(employees))

##========================Calculate annual salary and bonus.===============
def calculate_annual_salary(monthly_salary, bonus_percentage=10):
    annual_salary = monthly_salary * 12
    bonus = annual_salary * bonus_percentage / 100

    return {
        "annual_salary": annual_salary,
        "bonus": bonus,
        "total_compensation": annual_salary + bonus
    }

annual_sal = calculate_annual_salary(111000, 15)

##======================Return a dictionary containing department-wise average salaries.==================
def get_department_salary_summary(employees):

    departments = {
        emp['department']
        for emp in employees
    }

    return {
        department: (
            sum(
                emp['salary']
                for emp in employees
                if emp['department'] == department
            )
            /
            sum(
                1
                for emp in employees
                if emp['department'] == department
            )
        )
        for department in departments
    }
print(get_department_salary_summary(employees))

##==============================Add a new employee using keyword arguments. Return the updated employee list.========
def add_employee(employees, **employee_details):
    employees.append(employee_details)
    return employees

updated_employess = add_employee(employees,
    id=106, 
    name="Himanshu", 
    age=30,
    salary=65000, 
    department="IT"  
)

print(updated_employess)

##===========================Return the total of all supplied salaries==================
def salaries(employees):
    amount = [
        emp['salary']
        for emp in employees
    ]
    return tuple(amount)

def calculate_total_salary(*salaries):
    return sum(salaries)

print(calculate_total_salary(*salaries(employees)))

##=============Return the highest-paid employee from the specified department.==============
def get_department_highest_paid_employee(employees, department):
    if not employees:
        return

    dep_emp = [
        emp
        for emp in employees
        if emp['department'] == department
    ]

    if (not dep_emp):
        return
    else:
        return max(dep_emp, key=lambda emp:emp['salary'])

print(get_department_highest_paid_employee(updated_employess, 'IT'))

##=========================function to return salary statics=============
def get_salary_statistics(employees):
    if not employees:
        return
    return {
        'Total salary' : calculate_total_salary(*salaries(employees)),
        'Average salary' : calculate_average_salary(employees),
        'Highest salary' : get_highest_paid_employee(employees)['salary'],
        'Lowest salary' : min(employees, key=lambda emp:emp['salary'])['salary']
    }

statics = get_salary_statistics(updated_employess)
print(statics)

##=================Return employees whose salaries are greater than their own department's average.============
def get_employees_above_department_average(employees, department):
    if not employees:
        return
    dep_avg_salary = get_department_salary_summary(employees)[department]
    return [
        emp
        for emp in employees
        if emp['salary'] > dep_avg_salary
    ]

print("salry greater than avg dep salary:",get_employees_above_department_average(updated_employess, 'Engineering'))

##==========================Use your previous functions to generate an employee report. If include_salary=False, exclude salary information.==
def generate_employee_report(employees, include_salary=True):
    if not employees:
        return


##======================Return a dictionary containing department wise emp count.==================
def get_department_wise_emp(employees):

    departments = {
        emp['department']
        for emp in employees
    }

    return {
        department: sum(
            1
            for emp in employees
            if emp['department'] == department
        )
        for department in departments
    }
print(get_department_wise_emp(updated_employess))
    