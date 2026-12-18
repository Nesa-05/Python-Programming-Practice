from math import pow
p=float(input("Enter your amount:"))
n=int(input("Enter time in year:"))
r=int(input("Enter percent:"))

A=p*pow((1+(r/100)),n)
C=A-p
print("The compound interest is:",C)