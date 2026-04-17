#vegetable management system
#using python and mysql

import mysql.connector as db
con=db.connect(user='root',password='Nagarjuna@2003',\
           host='localhost',database='vegetable_shop')

cur=con.cursor()
cur.execute('select *from inventory')
data=cur.fetchall()
while True:
    value=input("1.Shop Opening\n2.Shop Closing\nEnter your choise : ")
    if value=='1':
        while True:
            username=input("Username : ")
            password=input("Password : ")

            if username == 'vcube' and password == 'vcube@26':
                print("Login successful!")
                break
            else:
                print("Invalid Credentials!!")
                

        cur.execute('delete  from inventory where qty=0')
        con.commit()
        
        print("\nInventory\n")
        #cur.execute('select *from inventory')
        cur.execute("SELECT item, qty, c_p, s_p FROM inventory")
        data=cur.fetchall()
        print(f"|  {'Item':<15}|  {'Qty':<10}|  {'Cost Price':<15}|  {'Sell Price':<15}|")
        print("-"*65)
        for r in data:
            print(f"|  {r[0]:<15}|  {r[1]:<10}|  {r[2]:<15}|  {r[3]:<15}|")

        while True:
            print()
            selection=input("1.Owner\n2.Customer\n3.Back\n\nEnter the person view : ")
            print()
            if selection=='1':
                if selection=='1':
    
                    cur.execute("SELECT item, qty, c_p, s_p FROM inventory")
                    data = cur.fetchall()

                    print(f"|  {'Item':<15}|  {'Qty':<10}|  {'Cost Price':<15}|  {'Sell Price':<15}|")
                    print("-"*65)

                    for r in data:
                        print(f"|  {r[0]:<15}|  {r[1]:<10}|  {r[2]:<15}|  {r[3]:<15}|")
                
                while True:
                    print("1.Add item\n2.Remove item\n3.Update\n4.View Inventory\n5.View customer Details\n6.Back\n")
                    select=input("Choose an option : ")
                    print()
                    if select=='1':
                        item=input("Enter the item : ")
                        cur.execute("SELECT * FROM inventory WHERE item=%s",(item,))
                        res = cur.fetchone()
                        if res is None:     
                            qty=float(input("Enter the quantity : "))
                            s_p=float(input("Enter the selling price : "))
                            c_p = float(input("Enter the cost price : "))
                            query = "insert into inventory(item,qty,c_p,s_p)values (%s,%s,%s,%s)"

                            cur.execute(query,(item,qty,c_p,s_p))
                            con.commit()
                            print("Item added successfully!")
                        else:
                            print("Item already exist!")
                    elif select=='2':
                        item=input("Enter the item : ")
                        cur.execute("select *from inventory where item = %s",(item,))
                        res=cur.fetchone()
                        if res:
                            cur.execute("DELETE FROM inventory WHERE item=%s",(item,))
                            con.commit()
                            print("Item removed successfully!")
                        else:
                            print("Item not found!!")

                    elif select == '3':
                        item=input("Enter the item : ")
                        cur.execute("SELECT * FROM inventory WHERE item=%s",(item,))
                        res = cur.fetchone()
                        if res is not None:
                            chos=input("1.Quantity\n2.Price\n3.Both\nWhat do you want to update : ")
                            if chos=='1':
                                qty=float(input("Enter the  quantity to add or remove including signs(+,-) : "))
                                query="update inventory set qty=qty+%s where item = %s"
                                cur.execute(query,(qty,item,))
                                con.commit()
                                print("Quantity updated successfully!")
                            elif chos=='2':
                                pri=float(input("Enter new Price : "))
                                query="update inventory set s_p=%s where item=%s"
                                cur.execute(query,(pri,item,))
                                con.commit()
                                print("Price updated successfully!")
                            elif chos=='3':
                                qty=float(input("Enter the new quantity : "))
                                pri=float(input("Enter new Price : "))
                                query="update inventory set qty=qty+%s,s_p=%s where item = %s"
                                cur.execute(query,(qty,pri,item,))
                                con.commit()
                                print("Quantity and Price updated successfully!")    
                    
                    #View Inventory
                    elif select == '4':
                        cur.execute("SELECT item, qty, c_p, s_p FROM inventory")
                        data=cur.fetchall()
                        print(f"|  {'Item':<15}|  {'Qty':<10}|  {'Cost Price':<15}|  {'Sell Price':<15}|")
                        print("-"*80)
                       
                        for r in data:
                            print(f"|  {r[0]:<15}|  {r[1]:<10}|  {r[2]:<15}|  {r[3]:<15}|")

                    #View customers details
                    elif select == '5':
                        query = """
                        SELECT c.id, c.name, c.m_no, c.email, o.item_name, o.qty
                        FROM customers c
                        JOIN orders o ON c.id = o.customer_id
                        """

                        cur.execute(query)
                        data = cur.fetchall()

                        print(f"| {'ID':<5} | {'Name':<15} | {'Mobile':<12} | {'Email':<23} | {'Item':<15} | {'Qty':<5} |")
                        print("-" * 95)

                        prev_id = None

                        for r in data:
                            if r[0] != prev_id:
                                print(f"| {r[0]:<5} | {r[1]:<15} | {r[2]:<12} | {r[3]:<23} | {r[4]:<15} | {r[5]:<5} |")
                                prev_id = r[0]
                            else:
                                print(f"| {'':<5} | {'':<15} | {'':<12} | {'':<23} | {r[4]:<15} | {r[5]:<5} |")


                    elif select == '6':
                        break

                    else:
                        print("Choose the correct option!")

                    print()
                    

            #Customer View
            elif selection=='2':
                item_cart={}
                cur.execute("select item,qty,s_p from inventory")
                data=cur.fetchall()
                while True:
                    print()
                    option=input("1.Add cart\n2.Remove cart\n3.Modify cart\n4.View cart\n5.Billing\n6.Back\nEnter your choice : ")
                    print()
                    #Add cart
                    if option=='1':
                        cur.execute("select item,qty,s_p from inventory")
                        data=cur.fetchall()
                        print(f"|  {'Item':<15}|  {'Qty':<10} | {'Sell Price':<15}| {'Item':<15} | {'Qty':<5} |")
                        print("-"*50)
                        cur.execute("DELETE FROM inventory WHERE qty=0")
                        con.commit()
                        for r in data:
                            print(f"|  {r[0]:<15}|  {r[1]:<10}| {r[2]:<15}|")
                        print()
                        item=input("Enter item name : ")
                        cur.execute("SELECT * FROM inventory WHERE item=%s",(item,))
                        res = cur.fetchone()
                        if res:
                            qty=float(input("Enter quantity : "))
                            if qty <= res[1]:
                                price = qty * res[3]
                                item_cart[item] = [qty, price]
                                cur.execute("update inventory set qty=qty-%s where item=%s",(qty,item,))
                                print("Item added to cart")
                            else:
                                print("Not enough stock")
                        else:
                            print("Item not available")
                    #Remove cart
                    elif option=='2':
                        item=input("Enter item to remove : ")

                        if item in item_cart:
                            qty=item_cart[item][0]
                            del item_cart[item]
                            cur.execute("update inventory set qty=qty+%s where item=%s",(qty,item,))
                            print("Item removed from cart")
                        else:
                            print("Item not in cart")
                    #Modify cart
                    elif option =='3':
                        item=input("Enter the item to modify : ")
                        if item in item_cart:
                            mod=int(input("Enter the quantity including signs(+,-) : "))
                            price=item_cart[item][1] / item_cart[item][0]
                            item_cart[item][0] += mod
                            if item_cart[item][0] <= 0:
                                del item_cart[item]
                                print("Item removed from cart")
                            else:
                                item_cart[item][1] = item_cart[item][0] * price

                        else:
                            print("Item not in cart")
                    #View cart
                    elif option == '4':
                        if not item_cart:
                            print("Cart is empty")
                            continue
                        print("\nCart Items")
                        total = 0
                        print(f"|{'Item':<10}|{'Qty':<5}|{'Price':<5}|")
                        for item in item_cart:
                            qty = item_cart[item][0]
                            price = item_cart[item][1]
                            print(f"|{item:<10}|{qty:<5}|{price:<5}|")
                            total += price
                        print()
                        print("Total amount to pay :", total)
                        
                    #Billing
                    elif option == '5':
                        if not item_cart:
                            print("Cart is empty")
                            continue

                        name = input("Enter your name : ")

                        while True:
                            mobile = input("Enter mobile : ")
                            if mobile.isdigit() and len(mobile) == 10 and mobile[0] in "9876":
                                break
                            else:
                                print("Invalid mobile!")
 
                        while True:
                            email = input("Enter email : ")
                            
                            if email.endswith("@gmail.com") and email.count("@") == 1:
                                username = email.split("@")[0]
                                
                                if username != "":
                                    break
                            
                            print("Invalid email!")

                        print("\n" + "="*75)
                        print(f"{'CUSTOMER BILL':^75}")
                        print("="*75)

                        # Customer details
                        print(f"Name   : {name}")
                        print(f"Mobile : {mobile}")
                        print(f"Email  : {email}")
                        print("-"*75)

                        # Table Header
                        print(f"| {'Item':<15}| {'Qty':<10}| {'Price':<10}| {'Total':<10}|")
                        print("-"*75)

                        grand_total = 0

                        # Cart items
                        for item in item_cart:
                            qty = item_cart[item][0]
                            price = item_cart[item][1]
                            total = qty * price
                            grand_total += total

                            print(f"| {item:<15}| {qty:<10}| {price:<10}| {total:<10}|")

                        print("-"*75)

                        # Total row
                        print(f"| {'Grand Total':<48}| {grand_total:<10}|")
                        print("="*75)

                        # Insert customer
                        cur.execute(
                            "INSERT INTO customers(name,m_no,email) VALUES(%s,%s,%s)",
                            (name, mobile, email)
                        )

                        customer_id = cur.lastrowid

                        # Insert orders
                        for item in item_cart:
                            qty = item_cart[item][0]
                            price = item_cart[item][1]

                            cur.execute(
                                "INSERT INTO orders(customer_id,item_name,qty,price) VALUES(%s,%s,%s,%s)",
                                (customer_id, item, qty, price)
                            )

                        con.commit()

                        print("\nOrder placed successfully!")
                        print("="*75)

                        item_cart.clear()

                    elif option=='6':
                        break

                    
            elif selection=='3':
                break
    elif value=='2':
        print("\n------ SHOP CLOSING REPORT ------")
        # Remaining Inventory
        cur.execute("SELECT item,qty FROM inventory")
        print("\nRemaining Stock:")
        data=cur.fetchall()
        print(f"|  {'Item':<15}|  {'Qty':<10}|")
        print("-"*35)
        for r in data:
            print(f"|  {r[0]:<15}|  {r[1]:<10}|")

        # Total Sales
        cur.execute("SELECT SUM(price) FROM orders")
        total_sales = cur.fetchone()[0]
        if total_sales is None:
            total_sales = 0
        print("\nTotal Sales:", total_sales)

        # Estimated Profit
        
        cur.execute("""
        SELECT SUM(o.qty*(i.s_p-i.c_p))
        FROM orders o
        JOIN inventory i
        ON o.item_name = i.item
        """)

        profit = cur.fetchone()[0]

        if profit is None:
            profit = 0

        print("Estimated Profit:", profit)

        print("\nShop Closed Successfully!")
        break
    else:
        print("Invalid choice!")
