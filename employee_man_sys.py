employees = [
    {
        "id": 101,
        "name": "Prince",
        "age": 27,
        "salary": 85000,
        "department": "Engineering"
    },
    {
        "id": 102,
        "name": "Rahul",
        "age": 29,
        "salary": 75000,
        "department": "HR"
    },
    {
        "id": 103,
        "name": "Amit",
        "age": 30,
        "salary": 95000,
        "department": "Engineering"
    },
    {
        "id": 104,
        "name": "Vikas",
        "age": 26,
        "salary": 65000,
        "department": "Finance"
    },
    {
        "id": 105,
        "name": "Sandeep",
        "age": 31,
        "salary": 110000,
        "department": "Engineering"
    }
]

#Printing all employee name
for emp in employees:
    print(emp['name'])
   
for emp2 in employees:
    #fetching user whose id is 102
    if emp2['id'] ==  102:
        print(emp2)

#Filtering employees who is from enginerring
enginerring_emp = [
    emp1
    for emp1 in employees
    if emp1['department'] == "Engineering"
]
print(enginerring_emp)


salar_max_80 = [
    emp3
    for emp3 in employees
    if emp3['salary'] > 80000
]
print(salar_max_80)

#total salary paid to all emp
total_salary = 0
max_salary = 0
avg_salary = 0
for sal in employees:
    total_salary += sal['salary']
    if sal['salary'] > max_salary:
        max_salary = sal['salary']

avg_salary = total_salary / len(employees)
print(total_salary)
print(max_salary)
print(avg_salary)

#adding a new emp
employees.append({
    "id": 106,
    "name": "Aman",
    "salary": 15000,
    "age" : 21,
    "department": "Engineering"
})

for emp4 in employees:
    if emp4['name'] == "Rahul":
        emp4['salary'] = 90000;

employees = [
    emp5
    for emp5 in employees
    if emp5['id'] != 104
]

print(employees)
print(len(employees))

##max salary using max();
print(max(employees, key = lambda emp5:emp5['salary']))

##unique department
unique_department = {
    emp6['department']
    for emp6 in employees
}

print(unique_department)

##department wise emp count 
department_count = {}
for emp7 in employees:
    department_count[emp7['department']] = (
        department_count.get(emp7['department'], 0) + 1
    )

print(department_count)