n=int(input("Enter rows:"))

for i in reversed(range(1,n+1)):
    for j in range(i-1):
        print(" ",end="")
    for k in range(n):   
        print("*",end="")
    print() 