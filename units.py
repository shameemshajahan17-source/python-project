unit=int(input("enter the units:"))
if(unit==100):
    print("Rs.2 per unit")
elif(101<=unit<=200):
    print("Rs.3 per unit")
elif(201<=unit<=300):
    print("Rs.5 per unit")
elif(unit>300):
    print("Rs.7 per unit")
