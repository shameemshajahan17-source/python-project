students=["sha","afrien","suja","viji","kamali","asmi","soni"]
while True:
    print("\n1.Add student")
    print("2.View student")
    print("3.Update student")
    print("4.Delete student")
    print("5.Exit")
    choice=int(input("Enter your choice:"))
    if choice==1:
        name=input("enter student name:")
        students.append(name)
        print("student added successfully")
    elif choice==2:
        print("student list:")
        for student in students:
            print(student)
    elif choice==3:
        old_name=input("enter student name to update:")
        if old_name in students:
            new_name=input("enter a new name:")
            index=students.index(old_name)
            students[index]=new_name
            print("student updated successfully")
        else:
            print("student not found")
    elif choice==4:
        name=input("enter student name to delete:")
        if name in students:
            students.remove(name)
            print("student name deleted successfully")
        else:
            print("student not found")
    elif choice==5:
        print("Thank you")
        break
    else:
        print("Invalid choice")
    
                   
               
