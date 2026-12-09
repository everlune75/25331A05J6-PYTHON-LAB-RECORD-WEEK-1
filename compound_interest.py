p=float(input("enter the principal amount: "))
r=float(input("enter the rate of intrest: "))
t=float(input("enter the time in years: "))
amount = p*(1+r/100)**t
ci=amount-p
print("compound intrest = ",ci)
print("total amount = ",amount)
