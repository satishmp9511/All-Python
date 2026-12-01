
menu = {
    '1':40,
    '2':50,
    '3':60,
    '4':70,
    '5':80,
    "6":90
}
def name():
    print("pizza=1:40rs,\npasta=2:50rs,\nburger=3:60rs,\nsalad=4:70rs,\ncoffee=5:80\njuse=6:90")

print("-----wellcame a ace cafe----- 🏬")
total=0

while True:
    print("---selet menu a you wonted:----")
    name()
    itam1=input("\nadd new order in yoer list(exit=e):")
    if itam1=="e":
        print("tanx to caming 🍀")    
        print(f"youer total:{total}")
        print("see you next time😊")
        break
    elif itam1 in menu:
        total+=menu[itam1]
        print(f"-youer new order add in list {itam1}:\n\n")
    elif itam1 not in menu:
        print(f"-youer order {itam1}not in menu \n\n")      
    
