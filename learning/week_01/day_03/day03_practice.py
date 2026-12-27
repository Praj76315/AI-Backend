# employess = [
#     {"id": 101, "name": "Prince", "salary": 85000},
#     {"id": 102, "name": "Rahul", "salary": 75000},
#     {"id": 103, "name": "Amit", "salary": 95000}
# ]

# ##practising enumeraters, zip

# ##===================Older method to print index and val of a list=========================
# for emp in range(len(employess)):
#     print(emp, employess[emp])

# ##===============with enumerate=======================##
# for ind,val in enumerate(employess):
#     print(ind,val)

# ##practising advance version of list comprenhension.

# ##==========================preparing name only list from employess===================
# names = [emp["name"] for emp in employess]
# print(names)

# ##================Fetching employess whose salary is >= 80k====================
# # high_salary = [
# #     emp["Salary"]
# #     for emp in employess
# #     if emp["salary"] >= 80000
# # ]
# # print(high_salary)

# ##==================Conditional expression inside comprehension=====================
# salary_status = [
#     "High" if emp["salary"] >= 90000 else "Normal"
#     for emp in employess
# ]
# print(salary_status)

# ##================performing airth operations something like making num square==============
# numbers = [1,2,3,4,5]
# square_num = [num**2 for num in numbers]
# print(square_num)



# ## Dictionary comprehension practice
# ##=======Let's assume we have to return a new dictionary from a collection which will have id as key and name as value======
# empploye_details = {
#     emp["id"] : emp['name']
#     for emp in employess
# }
# print(empploye_details)

# ##================Find employees earning above ₹80,000 and create an ID-to-salary mapping.===================
# high_salary_emp = {
#     emp["id"] : emp["salary"]
#     for emp in employess
#     if emp["salary"] > 80000
# }
# print(high_salary_emp)



##=======================Excercise Loop================
numbers = [10, 20, 30, 40, 50]
##=============Print only numbers greater than 25.=======
for num in numbers:
    if num > 25:
        print(num)

##==========Exercise 2 — Enumerate->Print each employee with an index starting from 1.========
employees = ["Prince", "Rahul", "Amit", "Vikas"]
for ind,emp in enumerate(employees, start = 1):
    print(ind,emp);

##practising zip()
names = ["Prince", "Rahul", "Amit"]
salaries = [85000, 75000, 95000]
for name, salary in zip(names, salaries):
    print(f"{name}: {salary}")

##==============Exercise 4 — List comprehension===========
##==============Create a list containing squares of all even numbers between 1 and 20==========
even_sqr = [
    num**2
    for num in range(1,21)
    if num % 2 == 0
]
print(even_sqr)

##=====================Exercise 5 — Dictionary comprehension==============
employees = [
    {"id": 101, "name": "Prince", "salary": 85000},
    {"id": 102, "name": "Rahul", "salary": 75000},
    {"id": 103, "name": "Amit", "salary": 95000}
]
##============Create a dictionary containing employee ID and salary for employees earning more than ₹80,000.=====
high_salary_emp = {
    emp["id"] : emp["salary"]
    for emp in employees
    if emp["salary"] > 80000
}
print(high_salary_emp)