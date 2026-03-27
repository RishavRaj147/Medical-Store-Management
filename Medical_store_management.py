import mysql.connector as con
mydb=con.connect(host='localhost',user='root',password='Rishav@225147',database='medical_store')
cur=mydb.cursor()

def add_medicine():#ADDING MEDICINE TO DATABASE
    mid=int(input("Enter medicine id : "))
    name=input("Enter medicine name : ")
    price=float(input("Enter price : "))
    quantity=int(input("Enter quantity : "))

    query="insert into medicine (mid,name,price,quantity) values(%s,%s,%s,%s)"
    cur.execute(query,(mid,name,price,quantity))
    mydb.commit()

    print("\n_______________Medicine added successfully !!_______________ \n")

def view_medicine():#FOR VIEWING MEDICINE FORM DATABASE
    cur.execute("select * from medicine")
    result=cur.fetchall()

    print("_"*50)
    for i in result:
        print(i)

def search_medicine():#FOR SEARCHING MEDICINE FROM DATABASE
    mid=int(input("Enter medicine id : "))
    cur.execute("select * from medicine where mid=%s",(mid,))
    result=cur.fetchone()

    if result:
        print("\nRecord found!!\n",result)
    else:
        print("\n_______________Not Found !!______________\n")

def update_medicine():# UPDATE ON MEDICINE IN DATABASE
    mid=int(input("Enter medicine id : "))
    price=float(input("Enter new price : "))
    quantity=int(input("Enter new quantity : "))

    cur.execute("update medicine set price=%s, quantity=%s where mid=%s",(price,quantity,mid))
    mydb.commit()

    print("\n_______________updated successfully !!_______________\n")

def delete_medicine():#TO DELETING MEDICINE FROM DATABASE 
    mid=int(input("Enter medicine id : "))
    cur.execute("delete from medicine where mid=%s",(mid,))
    mydb.commit()

    print("\n_______________Deleted Successfully !!_______________\n")

def billing():#FOR BILLING 
    mid=int(input("Enter medicine id : "))
    sell_qnt=int(input("Enter the quantity : "))
    cur.execute("select name,price,quantity from medicine where mid=%s",(mid,))
    record=cur.fetchone()

    if record:
        name=record[0]
        price=record[1]
        stock=record[2]

        if stock>=sell_qnt:
            total=price*sell_qnt
            new_quantity=stock-sell_qnt

            cur.execute("update medicine set quantity=%s where mid=%s",(new_quantity,mid))
            mydb.commit()

            print("\n----------BILL----------\n")
            print("NAME : ",name)
            print("PRICE : ",price)
            print("QUANTITY : ",sell_qnt)
            print("TOTAL_AMOUNT : ",total)
            print("\n")

        else:
            print("\n__________Insufficient Stock__________\n")
    else:
        print("\n__________Medicine not found!!__________\n")

def menu():#MAIN MENU 
    while True:

        print("PRESS 1 TO ADD MEDICINE ")
        print("PRESS 2 TO VIEW MEDICINE ")
        print("PRESS 3 TO SEARCH MEDICINE ")
        print("PRINT 4 TO UPDATE MEDICINE ")
        print("PRESS 5 TO DELETE MEDICINE ")
        print("PRESS 6 FOR BILLING ")

        print("PRESS 7 TO EXIT :)")
        
        choise=int(input("ENTER YOUR CHOISE : "))

        if choise==1:
            add_medicine()
        elif choise==2:
            view_medicine()
        elif choise==3:
            search_medicine()
        elif choise==4:
            update_medicine()
        elif choise==5:
            delete_medicine()
        elif choise==6:
            billing()
        elif choise==7:
            print("\n_______________Exiting_______________\n")
            break

        else:
            print("\n INVALID CHOISE \n")
            print("\n CHOOSE VALID OPTION \n")

menu()