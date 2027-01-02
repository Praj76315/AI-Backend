##==============Create a function to calculate square of a number=======
def get_sqr(num):
    return num**2

print(get_sqr(5))

##==============Create a function to check even or odd==================
def check_num_type(num):
    if num % 2 == 0:
        return "Even"
    else:
        return "Odd"

print("=======even======", check_num_type(4))
print("=======odd======", check_num_type(5))

##================Create a function to calculate annual salary with 10% default bonus==========
def calculate_salary(salary, percentage = 10):
    annual_salary = salary*12
    bonus = annual_salary * percentage / 100
    return annual_salary + bonus

print(calculate_salary(20000));
print(calculate_salary(20000,20));

##==================Create a function accepting multiple salaries and returning their total==========
def multiple_salary(*salaries):
    return sum(salaries)

print(multiple_salary(20000,40000,30000))

##==================Create a function accepting employee details using **kwargs============================
def employee_details(**kwargs):
    for key,val in kwargs.items():
        print(f"{key}: {val}")


employee_details(
    name="Prince",
    age=27,
    salary=85000,
    department="Engineering"
)

##======================Create a function to return the highest-paid employee=================
employees = [
    {"name": "Prince", "salary": 85000},
    {"name": "Rahul", "salary": 75000},
    {"name": "Amit", "salary": 95000}
]

def max_salary(employees):
    if not employees:
        return 0
    return max(employees, key=lambda emp:emp['salary'])

print(max_salary(employees))

##=====================Create a recursive factorial function======================
def fact(num):
    if num == 1:
        return 1
    return num * fact(num-1)

print(fact(6))