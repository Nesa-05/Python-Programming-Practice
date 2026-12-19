row=int(input("Enter rows:"))
col=int(input('Enter colums:'))

for i in reversed(range(row)):
    for j in range(col-i):
        print("*",end="")
    print()