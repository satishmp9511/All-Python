date=input("date dalo:")
mon=input("mon dalo:")
print("\t \t \t \t \t date:"+str(date)+":"+str(mon)+":2027")
print("-------------------------------------------------------")
print(" -ace shop 🏬- \t \t \t \t -goood 🌞 day-")
print("aager aap ne 200 ka item liya to aap ko 20% dis mele ga")
print("-------------------------------------------------------")
print("\t \t <🏪welcome a ace shop>")
print("-------------------------------------------------------")
a=input("customer ka name: ")
b=int(input("Biscuit  $ :"))
bq=int(input("kithe ne biscuit lene hi:"))
c=int(input("chip 🍟 $:"))
cq=int(input("kithe ne chip lene🍟 hi:"))
d=int(input("mitha $:"))
dq=int(input("kithe ne mitha  lene hi:"))
item=("Biscuit","chip🍟","mitha")
priecs=[b,c,d]
qnt=[bq,cq,dq]
total_b=b*bq
total_c=c*cq
total_d=d*dq
total=total_b+total_c+total_d
q_total=bq+cq+dq
discount=20*total/100
final_price=total-discount
li={
    "name":a ,
    "all item :":{
        "item 1" : b ,
        "item2 " : c ,
        "mitha" : d  }
}
print("-------------------------------------------------------")
for i in range(len(item)):
    print(f"{item[i]:10} qty:{qnt[i]}  price:{priecs[i]}")
if(total>200):
    print("aap ko 20% dis mel tha he ❤️--")
    print("customer totol $ is :" + str(final_price))
else:
    print("customer totoal $ is :" + str(total))
print("--------------------------------------------------------")
print("\n good by, \n and take youer 🫂 helth came agein")
print("\t \t \t \t \t -good luck 🍀🤞-=")
