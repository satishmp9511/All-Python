def decount(origan,discount):
    dis=origan*discount/100
    fial=origan-dis
    return f"fial vaule {fial}"
while True:
    try:
        print("----------------")
        print("1.ceak\n2.exit")
        choose=input("enter number:")
        if choose=="1":
            or_number=int(input("enter value:"))
            dis_number=int(input("enter discount:"))
            decount(or_number,dis_number)
        else:
            print("good by")
            break
    except ValueError:
        print("pl enter number")

