#EmployeeSearch.py <---Module Name
import pickle
def searchemployee():
    with open("C:\\Users\\Admin\\PycharmProjects\\EmpInfoProj.data", "rb") as fp:
        records=list()
        while(True):
            try:
                record=pickle.load(fp)
                records.append(record)
            except EOFError:
                break
    #Display the file records
    empno=int(input("Enter Employee No to Search:"))
    found=False
    for record in records:
        if(record[0]==empno):
            found=True
            break
    print("-"*50)
    if(found):
        print("\tEmployee Found-Valid Employee")
    else:
        print("\tEmployee Does Not Exist--Invalid Employee")
    print("-"*50)