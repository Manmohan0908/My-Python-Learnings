"""WAP to check if a list contains a palindrome of elements. (Hint: use copy( ) method)
 [1, 2, 3, 2, 1]
 [1, “abc”, “abc”, 1]"""
list = []
list.append(input("Enter no.: "))
list.append(input("Enter no.: "))
list.append(input("Enter no.: "))
list.append(input("Enter no.: "))

cp_list = list.copy()
cp_list.reverse()
print(list)
if(cp_list == list):
    print("Palindrom list")
else:
    print("Not palindrone")