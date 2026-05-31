student = {} 

while True :
    print ("\n-------STUDENT MANAGER APP------")
    print("1. add student")
    print("2.view students")
    print("3. check result")
    print("4. exit")

    choice = input ("enter your choice: ")


    #add student 
    if choice =="1":
        name = input("enter your name:")
        marks = int (input("enter marks: "))
        student [name] = marks
        print(f"{name} successfully added!")



    elif choice =="2":
        if not student:
            print("no student found!")
        else:
            for name, marks in student.items():
                print(name, ":" , marks)

    elif choice == "3":
        name = input("enter student name: ")

        if name in student :
            marks = student[name]

            if marks >= 40:
                print("pass")
            else:
                print("fale")

        else:
            print("student not found!")            
            
    elif choice =="4":
        print("exiting....")
        break

    else:
        print("invalid input")
            
          