actual_cost=float(input("Enter the price:"))
sale_amount=float(input("Enter the sales amount:"))
if sale_amount>actual_cost:
    amount=sale_amount-actual_cost
    print("Total profit = {0}".format(amount))
else:
    print("No profit!!!")