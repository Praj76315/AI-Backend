emp_name = input("Enter employee name:")
emp_id = int(input("Enter employee id:"))
emp_age = int(input("Enter employee age:"))
experience = int(input("Enter employee experience:"))
monthly_salary = int(input("Enter employee monthly salary:"))
is_active = bool(input("Enter employee status:"))
emp_performance  = int(input("Enter employee performance score between 0 to 10:"))
status = 'Active'
annual_salary = monthly_salary * 12
bonus = annual_salary // 10
annual_compensation = annual_salary + bonus
performance_eligbality = False
if experience >= 5 and emp_performance >= 8 and is_active:
    performance_eligbality = True
else:
    performance_eligbality = False

if is_active:
    status = 'Active'
else:
    status = 'Inactive'

print(f"Name: {emp_name}")
print(f"Employee ID: EMP{emp_id}")
print(f"Age: {emp_age}")
print(f"Experience: {experience}")
print(f"Monthly Salary: {monthly_salary}")
print(f"Annual Salary: {annual_salary}")
print(f"Annual Bonus: {bonus}")
print(f"Total Compensation: {annual_compensation}")

print(f"Promotion Eligible: {performance_eligbality}")
print(f"Status: {status}")