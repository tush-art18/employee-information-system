#EmployeeAdd.py <---Module Name
import pickle
def addemployee():
    with open("C:\\Users\\Admin\\PycharmProjects\\EmpInfoProj.data", "ab") as fp:
        try:
            print("-"*50)
            eno=int(input("Enter Employee No:"))
            ename=input("Enter Employee Name:")
            empsal=float(input("Enter Employee Salary:"))
            print("-"*50)
            #Plese the employee values in list object
            lst= list()
            lst.append(eno)
            lst.append(ename)
            lst.append(empsal)
            #Save the employee object into file by using dump()
            pickle.dump(lst, fp)
            print("\tEmployee Data Successfully Saved In File")
        except ValueError:
            print("\tDon't Enter Alnums, strs and Symbols For sno, empsal")