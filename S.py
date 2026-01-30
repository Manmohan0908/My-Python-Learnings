# WAP to find the sum of first n numbers. (using while)
"""n = int(input("enter a no. : "))
sum = 0
i = 0
while i <= n:
    sum += i
    i += 1
print(sum)"""
#  WAP to find the factorial of first n numbers. (using for)
n = int(input("enter a no. : "))
fct = 1
for i in range(1,n+1):
    fct *= i
print(fct) 