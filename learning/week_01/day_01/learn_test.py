employee_name = "Prince"
employee_id = 424
experience = 6
monthly_salary = 150000
is_active = 1

print(f"Employee name is: {employee_name} and his employee id is: {employee_id} with an experience of:{experience}. He is getting {monthly_salary}");

annual_salary = monthly_salary * 12
bonus = annual_salary // 10
annual_compensation = annual_salary + bonus

print(f"Annual Salary: {annual_salary}")
print(f"Bonus: {bonus}")
print(f"Annual Compensation: {annual_compensation}")

performance_score = 9

if experience >= 5 and performance_score >= 8 and is_active:
    print("Employee is eligable")
else:
    print("Employee is not eligable")

num = int(input("Enter a number:"))

if num > 0:
    print(f"Number is positive:{num}")
    if num % 2 == 0:
        print("Number is even")
    else:
        print("Number is odd")
elif num < 0:
    print(f"Number is negative:{num}")
elif num == 0:
    print(f"Number is zero:{num}")
