import sqlite3
import datetime

try:
    conn = sqlite3.connect(r'1.db')
    con = conn.cursor()
    today = datetime.date.today()
    date = today.strftime("%d:%m:%Y")

    def show_all_pro():
        print('-----------------------------------------------------') 
        con.execute('SELECT * FROM Products')
        all_products = con.fetchall() 
        for product in all_products:
            print(product)
        print('-----------------------------------------------------') 

    def u_q():
        try:
            P_I = int(input("enter Products id:"))
            Q = int(input("enter a number you add:"))
            con.execute('UPDATE Products SET quantity=quantity+? WHERE product_id=?', (Q, P_I))
            conn.commit()
            print("Quantity updated successfully!")
        except ValueError as f:
            print(f'only enter number: {f}')

    def p_q():
        try:
            print("choose one...\n1.+ in product price\n2.- in product price")
            choose_3 = input("choose number:")
            if choose_3 == '1':
                P_I = int(input("enter Products id:"))
                P = int(input("enter amount to add:"))
                con.execute('UPDATE Products SET price=price+? WHERE product_id=?', (P, P_I))
                conn.commit()
            elif choose_3 == '2':
                P_I = int(input("enter Products id:"))
                P = int(input("enter amount to reduce:"))
                con.execute('UPDATE Products SET price=price-? WHERE product_id=?', (P, P_I))
                conn.commit()
            print("Price updated successfully!")
        except ValueError as f:
            print(f'only enter number: {f}')

    def id_():
        print('-----------------------------------------------------')
        print('admin hello')
        print('what update to you \n1=Products_quantity\n2=Products_price')
        print('-----------------------------------------------------')
        choose_2 = input("choose a number:")
        print('-----------------------------------------------------')
        if choose_2 == '1':
            u_q()
        elif choose_2 == '2':
            p_q()
        else:
            print("you choose wrong..")

    def total_ceak(name, cart):
        if not cart:
            print("Cart is empty!")
            return

        len_cart = len(cart)
        pr_save = []
        total = 0
        for i in cart:
            con.execute('SELECT price FROM Products WHERE product_id=?', (i,))
            pr = con.fetchone()
            if pr:
                pr_save.append(pr[0])
                total += pr[0]
                con.execute('UPDATE Products SET quantity=quantity-1 WHERE product_id=?', (i,))

        print('-----------------------------------------------------')
        print("------(: welcome to ACE shop :)------")
        print(f"Customer Name: {name}")
        for i in range(0, len(cart)):
            print(f"id:{cart[i]} = price:{pr_save[i]}")
        print('-----------------------------------------------------')
        print(f"your total is {total}\t\t\tdate:{date}")
        print('-----------------------------------------------------')

        con.execute('INSERT INTO Sales (name, quantity_sold, total_amount, sale_date) VALUES (?, ?, ?, ?)', (name, len_cart, total, date))
        conn.commit()

    def go_to():
        cart = []
        print('-----------------------------------------------------')
        name = input("enter name: ")
        while True:
            try:
                print("1.add in cart\n2.checkout & exit")
                choose_9 = input("enter a number:")
                if choose_9 == '1':
                    pro_id = int(input("enter product id:"))
                    con.execute('SELECT price FROM Products WHERE product_id=?', (pro_id,))
                    result = con.fetchone()
                    if result:
                        cart.append(pro_id)
                        print("added to your cart :)")
                    else:
                        print("ID not found")
                else:
                    print("TNX you to come")
                    break
                print('-----------------------------------------------------')
            except ValueError as f:
                print(f'only enter number {f}')
                
        print('-----------------------------------------------------')
        total_ceak(name, cart)

    while True:
        print('\n----- welcome to ACE shop -----')
        print('1.show all product\n2.go to buy\n3.exit\n(Type "ace" for admin menu)')
        print('-----------------------------------------------------') 
        choose_1 = input("choose one number : ")
        if choose_1 == '1':
            show_all_pro()
        elif choose_1 == '2':
            go_to()
        elif choose_1.lower() == 'ace':
            id_()
        elif choose_1 == '3':
            print('Good Bye')
            break
        else:
            print("Invalid choice!")

except sqlite3.Error as f:
    print(f'Database error: {f}')
