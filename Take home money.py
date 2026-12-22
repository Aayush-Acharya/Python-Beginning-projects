HourlyRate=float(input("Enter your hourly rate: "))
HoursWorked=int(input("How many hours did you worked?: "))
Taxes=int(input("Capital Taxes applied (in percentage): ")) 
Additional=int(input("Any additional expenses??: "))                 

Tot=HourlyRate*HoursWorked
TaxAmt=Tot*(Taxes/100)

Total=Tot-TaxAmt-Additional

print(f"Your total takehome Money is {Total:.2f} with Total tax deduction of {TaxAmt:.2f}")

