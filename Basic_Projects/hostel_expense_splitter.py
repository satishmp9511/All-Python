su = int(input("how many suthden :"))
rent = int(input("enter a hoteal reant:"))
food = int(input("enter a food you spend a m :"))
el = int(input("enter a electricity units you spend:"))
el_unit = int(input("how units you spend:"))
total_el = el*el_unit
total = rent+food+total_el
avg = total/su
print("all you give a ", avg)
