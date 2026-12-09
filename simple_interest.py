p=float(input("enter the principal amount: "))
r=float(input("enter the rate of intrest: "))
t=float(input("enter the time in years: "))
si = (p*t*r)/100
print("simple intrest is ",si)
total = p+si
print("total amount should be paid is: ",total)
