def re4():
    with open(r"tb.txt","r") as f:
        read=f.read()
        print(read)
def addin():
    addincome=input("enter amount:")
    with open (r"tb.txt","a+") as ff:
        ff.write(f"$.{addincome}\n")
        print(f"you add income {addincome}")

def addex():
    addexpense=input("enter expense:")
    with open (r"tb.txt","a+") as fff:
        fff.write(f"@.{addexpense}\n")
        print(f"you add expense {addexpense}")

def de():
    with open (r"tb.txt","w") as ffff:
        ffff.write(f"welcome to yoyo\n")
        print("all history delete.")

while True:
    print("\n------------------------------------------")
    print("--welcame to personal budet tracker--")
    print("------------------------------------------")
    print("1.add income\n2.add expense\n3.delete history\n4.view history\n5.exit")
    print("------------------------------------------")
    num=input("choose a number:")
    if num=="1":
        addin()
    elif num=="2" :
        addex()
    elif num=="3" :
        de()
    elif num=="4":
        re4()
    elif num=="":
        continue
    else:
        print("good by see you next time.")
        print("------------------------------------------")
        break
print("good by...")
