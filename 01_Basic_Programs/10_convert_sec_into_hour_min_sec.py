t=int(input("Enter seconds:"))
h=t/3600
m=(t%3600)/60
s=(t%3600)%60
print("Hours:",round(h,2))
print("Minutes:",round(m,2))
print("Seconds:",round(s,2))