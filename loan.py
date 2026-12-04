age=int(input("enter the  age:"))
salary=int(input("enter the salary:"))
if(age>=18):
    print("eligible for loan")
    if(salary>=25000): 
       print("eligible for loan")
    else:
       print("Not eligible salary for loan")
else:
    print("Not eligible age for loan")
