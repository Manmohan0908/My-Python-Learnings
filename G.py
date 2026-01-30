# WAP to find the greatest of 3 numbers entered by the user.
a = int(input("Enter a no. : "))
b = int(input("Enter a no. : "))
c = int(input("Enter a no. : "))

if(a > b and a>c):
    print("greatest no. is ",a)
elif(b>a and b>c):
    print("greatest no. is ",b)
elif( c>a and c>b):
    print("greatest no. is ",c)

