def r_ceak(radi):
    degree=radi*180/3.14
    print(f"degree is {degree}")
while True:
    try:
        print("----------------")
        print("1.ceak\n2.exit")
        choose=input("enter number:")
        if choose=="1":
            radian=int(input("enter radian:"))
            r_ceak(radian)
        else:
            print("good by")
            break
    except ValueError:
        print("pl enter number")
