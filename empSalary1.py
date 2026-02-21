import ScietificCalc
print("division : ",ScietificCalc.div(10,2))
EmpName=input("Enter Employee Name : ")
EmpID=int(input("Enter Employee ID :"))
salary=float(input("Enter Salary :"))
bonusPer=float(input("Enter Bonus Percentage :"))
bSalary=(bonusPer/100)*salary
totSalary=salary+bSalary
print()
print()
print("==================================================")
print("============== EMPLOYEE SALARY SLIP ==============")
print("==================================================")
print()
print("Employee ID \t\t\t\t",EmpID)
print("Employee Name \t\t\t\t",EmpName)
print("Employee Salary \t\t\t",salary)
print("Employee Bonus per \t\t\t",bonusPer)
print("Employee Bonus Salary \t\t\t",bSalary)
print("==================================================")
print("Employee Total Salary \t\t\t",totSalary)

