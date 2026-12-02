import random 
itam=("r","p","s")
com=random.choice(itam)
man=input("choose ❤️ 🪨 🧾 ✂️ ❤️: r,p,s :")
print(f"you chose :{man}\t cam chose :{com}")
if (man==com):
    print(f"game tie cam and yousame typed 🍀🤣same")
elif(man=="r"):
    if(com=="p"):
        print(f"you loose a game com chose 🧾: {com}")
    elif(com=="s"):
        print(f"you win a game com chose ✂️:{com}")
elif(man=="p"):
    if(com=="r"):
        print(f"you win a game com chose 🪨: {com}")
    elif(com=="s"):
        print(f"you loose a game com chose ✂️: {com}")
elif(man=="s"):
    if(com=="r"):
        print(f"you loose a game com chose 🪨: {com}")
    elif(com=="p"):
        print(f"you win a game com chose 🧾: {com}")
else:
    print(f"you not chose 🪨 🧾 ✂️  r,p,s you chose 😊: {man}")
print("game end🤞")
