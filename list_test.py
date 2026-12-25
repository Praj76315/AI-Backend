employees = ["Prince", "Arnaw", "Aryan", "Arnav"]
print(employees)

##Inserting a value in list
employees.append("Ayan");
print(employees)

##inserting a value at specific postion
employees.insert(1, "Atharv")
print(employees)

##updating a value of list
employees[2] = "Arnav"
print(employees)

##removing a value from list
employees.remove("Arnav")
print(employees)

##removing value using index
employees.pop(1)
print(employees)

##sorting list
employees.sort()
print(employees)

## reversing list
employees.reverse()
print(employees)

## inserting multiple value
employees.extend(["Kajal", "Ananya", "Awantika", "Aarohi"])
print(employees)

## checking the length of list
print(len(employees));

## checking if any value is existing in list or not
if "Prince" in employees:
    print("Prince is their in list")

## clearing the list
employees.clear()
print(employees)

