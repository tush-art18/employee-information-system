#EmployeeMainProject.py <---Main Project
from EmpMenu import menu
from EmployeeAdd import addemployee
from EmployeeDelete import deleteEmployee
from EmployeeUpdate import updateEmployee
from EmployeeView import viewemployee, viewallemployee
from EmployeeSearch import searchemployee
while(True):
    try:
        menu()
        ch=int(input("Enter Your Choice:"))
        match(ch):
            case 1:
                addemployee()
            case 2:
                deleteEmployee()
            case 3:
                updateEmployee()
            case 4:
                viewemployee()
            case 5:
                viewallemployee()
            case 6:
                searchemployee()
            case 7:
                print("\tThanks for using this Project")
                break
            case _:
                print("Your Selection of Operation is Wrong-try again")
    except EOFError:
        print("\tDon't enter Alnums, strs and symbols for choice-try again")