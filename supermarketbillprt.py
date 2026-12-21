name = input("Enter Your Name:  ")

#List of items
lists = ''''
Bingo           Rs 20/packet
Biscuits        Rs 40/packet
Chocolates      Rs 30/packet
Face Wash       Rs 150/product
Chips           Rs 10/packet
Shirt           Rs 400/piece
Pant            Rs 800/piece
Cap             Rs 150/piece
'''

#Diclearation
price = 0
pricelist =[]
totalprice = 0
Finalprice = 0
ilist = []
qlist = []
plist  = []


#Rate for each items 
items = {'bingo' : 10, 'biscuits' : 40 , 'chocolates' : 30 , 'face Wash' : 150 , 'chips' : 10, 'shirt' : 400, 'pant' : 800, 'cap': 150}

while True:
    option = input("Press 1 for list or 2 to exit:  ")
    if option == '2':
        print("Thank you for shopping visit again")
        break
    elif option == '1':
        print(lists)
        
        while True:
            inp1 = input("To buy press 1 or press 2 to exit: ")
            if inp1 == "2":
                print("Thank you for shopping visit again")
                break
            elif inp1 == '1':
                item = input("Choose your items:  ").lower()
                while True:
                    quantity_input = input ("Enter quantity:  ")
                    if quantity_input.isdigit():
                        quantity = int(quantity_input)
                        break
                    else:
                        print("please enter a valid quantity.")

                if item in items:
                    price = quantity * items [item]
                    pricelist.append((item, quantity, items[item], price))
                    totalprice += price
                    ilist.append(item)
                    qlist.append(quantity)
                    plist.append(price)
                else:
                    print("selected item is not available. sorry for the inconvenience.")
                   
            tax = (totalprice * 18) / 100
            finalamount = tax + totalprice

            print(25 * "=", "Alluraiah Supermarket", 25 * "=")
            print(28 * " " , "Hyderabad")
            print("Name:", name, 30*" " , "Nov 11 2026")
            print(75 * "-")
            print("sno", 10 * " ", 'items' , 8 * " ", 'quantity', 8 * " ", 'price')
            for i in range(len(pricelist)):
                print(i , 13 * " ", ilist[i], 8 * " ", qlist[i],8 * " ", plist[i])
            print(75 * "-")
            print(50 * " ", 'Total amount:','Rs',totalprice)
            print("Tax amount", 50 * " ", 'Rs' , tax) 
            print(75 * "-")
            print(50 * " ", 'Final amount:','Rs', finalamount)
            print(75 * "-")
            print(20 * " ", "Thank You & Visit Again")
            print(75 * "-")