#EmployeeDelete.py <---Module Name
import pickle
def deleteEmployee():
    with open("C:\\Users\\Admin\\PycharmProjects\\EmpInfoProj.data", "rb") as fp:
        records=list()
        while (True):
            try:
                record=pickle.load(fp)
                records.append(record)
            except EOFError:
                break
    #Except employee no for deleting
    found=False
    empno=int(input("Enter Employee Number To Deleting:"))
    for index in range(len(records)):
        found=True
        recindex=index
        break
    if(found):
        del records[recindex]
        with open("C:\\Users\\Admin\\PycharmProjects\\EmpInfoProj.data", "wb") as fp:
            for record in records:
                pickle.dump(record, fp)
        print("\tEmployee Deleted -- Verify!")
    else:
        print("Employee Data Does Not Exist")