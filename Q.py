# using for
#  Print the elements of the following list using a loop: 
"""n = [1, 4, 9, 16, 25, 36, 49, 64, 81,100] 
for i in n:
    print(i)"""
# Search for a number x in this tuple using loop:
n =  (1, 4, 9, 16, 25, 36, 49, 64, 81,100)
print(n)
x = int(input("Enter a no."))
k = 0
for i in n:
    if(i == x):
        print("at index",k)
        break
    k += 1