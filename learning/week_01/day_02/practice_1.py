#Practising List
employees = [
    {
        "id": 101,
        "name": "Prince",
        "salary": 85000,
        "department": "Engineering"
    },
    {
        "id": 102,
        "name": "Rahul",
        "salary": 75000,
        "department": "HR"
    },
    {
        "id": 103,
        "name": "Amit",
        "salary": 95000,
        "department": "Engineering"
    }
]

employees.append({
    "id": 104,
    "name": "Aman",
    "salary": 15000,
    "department": "Engineering"
})

#Employee list after adding new record
print(employees)

employees.pop(1)
#Employee list after removing 1 record
print(employees)
print(len(employees))

#practising tuple
employee = (105,"Raviraj","Engineering")
id,name,department = employee
print(name)

#practising set
ids = [101, 102, 103, 101, 104, 102, 105]
print(set(ids))

#practicing dictionary
employee_dict = {
    "id": 103,
    "name": "Amit",
    "age": 39,
    "salary": 95000
}

employee_dict['department'] = "Engineering"
employee_dict['salary'] = 105000

print(employee_dict)

print(employee_dict.get("role", "Manager"))

employee_dict.pop("age")

print(employee_dict)

#practising collection
for emp in employees:
    if emp['department'] == "Engineering":
        print(emp)