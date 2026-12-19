seat=input("enter seat type: ")

if seat=="regular":
    price=150
elif seat=="premium":
    price=250
elif seat=="vip":
    price=400
else:
    price=0

if price==0:
    print("invalid seat type")
else:
    tickets=int(input("enter number of tickets: "))
    total=price*tickets
    print("total bill:",total) 