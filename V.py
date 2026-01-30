# Write a recursive function to calculate the sum of first n natural numbers. 
"""def sumnum(a):
    if (a == 0):
        return 0
    return a + sumnum(a-1)

print(sumnum(6))"""

#Write a recursive function to print all elements in a list.
# Hint : use list & index as parameters.
list = [1,4,6,"as","eras",7.9]

def prls(ls,i):
    if(i==len(ls)):
        return
    print(ls[i])
    prls(ls,i+1)
    
prls(list,0)