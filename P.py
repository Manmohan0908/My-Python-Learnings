# using while loop

# Print numbers from 1 to 100. 
"""i = 1
while i <= 100:
    print(i)
    i += 1"""
# Print numbers from 100 to 1.
"""i = 100
while i >= 1:
    print(i)
    i -= 1 """
# Print the multiplication table of a number n. 
"""n = int(input("enter a no. :"))
i = 1
while i <= 10 :
    print(i*n)
    i += 1"""
# Print the elements of the following list using a loop: 
# [1, 4, 9, 16, 25, 36, 49, 64, 81,100]
"""i = 1
while i <= 10:
    print(i*i)
    i += 1 """
#  Search for a number x in this tuple using loop:
n = [1, 4, 9, 16, 25, 36, 49, 64, 81,100] 
x = int(input("enter a no."))
i = 0 
while i <= len(n)-1:
    if(n[i] == x):
        print("no. at idex",i)
        break
    i += 1