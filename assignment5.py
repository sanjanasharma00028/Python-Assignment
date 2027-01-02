emp_name=input("Enter your name:")
hours=float(input("Enter working hours per day:"))
days=int(input("Enter number of working days:"))
payment=float(input("Enter payment per hour:"))
total_hours=hours*days
print("Total working hours:",total_hours)
total_salary=total_hours*payment
print("Total salary:",total_salary)
average_salary=total_salary/days
print("Average daily salary:",average_salary)
tax=total_salary*5/100
print("5% Tax:",tax)
de=total_salary-tax
print("Salary after deducting 5% tax:",de)
