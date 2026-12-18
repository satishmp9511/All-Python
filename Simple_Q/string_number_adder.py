def sum_str(str_1,str_2):
    total_str=None
    if str_1=="" or str_2=="":
        print("Invalid Operation")
    elif int(str_1)<0 or int(str_2)>=0:
        total=int(str_1)+int(str_2)
        total_str=str(total)
    return total_str
