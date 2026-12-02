while True:
    print("wellcome to code")
    print("1.decode\n2.ser_code\n3.exit")
    code=input("enter number?:")
    if code=="1":
        print("wellcome decode mass")
        rl_code=""
        decode=input("enter code:")
        for i in decode:
            de_number=ord(i)-150
            rl_code+=chr(de_number)
        print(f"your real mass is :{rl_code}:")
    elif code=="2":
        print("wellcome real mass")
        decode_code=""
        realcode=input("enter code:")
        for i in realcode:
            real_number=ord(i)+150
            decode_code+=chr(real_number)
        print(f"your real mass is :{decode_code}:")
    else:
        print("good by..")
        break
    
