try:
    import sqlite3
    conn= sqlite3.connect
    conn= sqlite3.connect(r'df.db')
    con=conn.cursor()

    # sqlite to use a with  that case not cose a sqlite esay use to sqlite
    # with sqlite3.connect(r'C:\Users\INOOOOOOO\Desktop\hi\sql\df.db')as c:
    #     name='satish'
    #     n=c.cursor()
    #     n.execute("SELECT bal FROM account WHERE name=?",(name,))
    #     hi=n.fetchone()[0]
    #     print(hi)   
    
    while True:
        print("------------------------------")
        print("----wellcome to ACE Babk----")
        print("1.login\n2.new login\n3.Exit")
        print("------------------------------")
        choose_1=input("choose a one number:")
        if choose_1=="1":
            name=input("enter your name:")
            password=input("your password:")
            con.execute("SELECT * FROM account WHERE name = ? AND pass = ?", (name, password))
            user_record = con.fetchone() 
            if user_record:
                while True: 
                    print("------------------------------")
                    print("1.total BL\n2.D\n3.W\n4.Exit")
                    print("------------------------------")
                    choose_2=input("choose a number:")
                    if choose_2=="1":
                        print("------------------------------")
                        con.execute("SELECT bal FROM account WHERE name=?",(name,))
                        con_l=con.fetchone()[0]
                        h_append=f"your total BL is ({con_l})"
                        print(h_append)
                    elif choose_2=="2":
                        try:
                            print("------------------------------")
                            d_=int(input("enter ammount:"))
                            con.execute("UPDATE account SET bal = bal + ? WHERE name = ?",(d_,name))
                            conn.commit()
                            con.execute("SELECT bal FROM account WHERE name=?",(name,))
                            con_l=con.fetchone()[0]
                            conn.commit()
                            h_append=f" hi {name} your ammount {d_} add in your acoount total BL is {con_l}"
                            print(h_append)        
                        except:
                            pass
                    elif choose_2=="3":
                        try:
                            print("------------------------------")
                            con.execute("SELECT bal FROM account WHERE name=?",(name,))
                            con_l=con.fetchone()[0]
                            w_=int(input("enter ammount:"))
                            if w_<=con_l:
                                con.execute("UPDATE account SET bal = bal - ? WHERE name = ?",(w_,name))
                                conn.commit()
                                con.execute("SELECT bal FROM account WHERE name=?",(name,))
                                con_l=con.fetchone()[0]
                                h_append=f" hi {name} your ammount {w_} withre in your acoount total BL is {con_l}"
                                print(h_append)
                            else:
                                print("--> Error: Insufficient Balance!")        
                        except:
                            pass
                    else:
                        print("good by")
                        break
            else:
                print("--> Error: Invalid Name or Password! Please try again.")
        elif choose_1=="2":
            print("------------------------------")
            name_in=input("enter yor name:")
            pass_in=input("enter your new password:")
            con.execute("INSERT INTO account(name, pass, bal) VALUES (?, ?, ?)", (name_in, pass_in, 0))
            conn.commit()
            print(f"weloocme a new account\nhi {name_in} pass {pass_in} total BL:0")
            print("------------------------------")
        else:
            print("good by ..")
            print("------------------------------")
            break
    conn.close()
except:
    pass
