Bill=float(input("Enter the total bill"))
Tip=float(input("Enter total Tip percentage you would like"))
no_peop=int(input("total no of people eating"))

total=Bill+(Bill*Tip/100)
final=total/no_peop

print(f"The total per person bill is {final:.2f}")