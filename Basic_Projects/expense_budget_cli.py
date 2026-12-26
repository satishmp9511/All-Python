print("----Personal Expense----")
fileurl=r"C:\Users\INOOOOOOO\OneDrive\Desktop\fake\txt\hib.txt"

budget={}

def sr():
    print("1.add income\n2.add expense\n3.delete history\n4.view history\n5.exit")

with open(fileurl,"a+") as bf:
    for i in bf:
        if i.strip():
            ii=i.split("=")
            nb=ii[0].strip()
            vb=int(ii[1].strip())
            budget[nb]=vb

def delete():
    with open(fileurl,"w") as df:
        df.write("----Personal Expense----\nbudget=0\n")

def view():
    with open(fileurl,"r") as vf:
        read=vf.read()
    print(f"{read}")

while True:
    sr()
    choose=input("enter(choose) number:")
    if(choose=="1"):
        print("hi")
    elif(choose=="2"):
        pass
    elif(choose=="3"):
        delete()
    elif(choose=="4"):
        view()
        print(budget)
    else:
        print("Good By...")
        break

print("see you next time")
