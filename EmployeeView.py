#EmployeeView.py <---Module Name
import pickle
def viewemployee():
    with open("C:\\Users\\Admin\\PycharmProjects\\EmpInfoProj.data", "rb") as fp:
        records=list()
        while(True):
            try:
                record=pickle.load(fp)
                records.append(record)
            except EOFError:
                break
    #Display the file records
    empno=int(input("Enter Employee No to View Details:"))
    found=False
    for record in records:
        if(record[0]==empno):
            found=True
            rec=record
            break
    if(found):
        print("-"*50)
        print("\tEmployee Number: {}".format(rec[0]))
        print("\tEmployee Name: {}".format(rec[1]))
        print("\tEmployee Salary: {}".format(rec[2]))
        print("-"*50)
    else:
        print("Employee Does Not Exist")

def viewallemployee():
    with open("C:\\Users\\Admin\\PycharmProjects\\EmpInfoProj.data", "rb") as fp:
        print("-"*50)
        print("\tENO\t\tNAME\t\tSALARY")
        print("-"*50)
        while(True):
            try:
                record=pickle.load(fp)
                for val in record:
                    print("\t{}".format(val), end="\t")
                print()
            except EOFError:
                print("-"*50)
                break