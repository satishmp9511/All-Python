print("===============================================================")
print("date:06/06/2008,")
print("\t  \t 🏫 SCHOOL CANTEEN RECEIPT")
print("===============================================================")
menu = ("Samosa", "Chai", "Juice", "Biscuit", "Burger")
prices = {"0":10,"1":8,"2":15,"3":5,"4":30}
name_su=input("input suden name:")
order=input("order name:"
" Samosa 0, Chai1, Juice2, Biscuit3, Burger4 :")
print("---------------------------------------------------------------") 
print(f"Unique items: {order}")
total=0
print(f"Student : {name_su.upper()}")
discount=0
unique_items = set(order)
for itam in order:
    total = total + prices[itam]
if(total>=50):
    discount = 15 * total / 100
    print("you have 15% ;")
    print(discount)
else:
    print(total)
print(f"Payable : Rs. {total - discount}")
print('===============================================================')
print("good by🏬 \t \t \t \t \t good luck🍀")
print("===============================================================")
