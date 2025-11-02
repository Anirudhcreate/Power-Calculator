b=int(input("Enter the number whose power you wish to find: "))
e=int(input("Enter the exponent to which you wish to raise it to: "))
r=1
for i in range (e):
    r=r*b
print("The result is " , r)
