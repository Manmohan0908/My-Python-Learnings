""" Figure out a way to store 9 & 9.0 as separate values in the set. 
 (You can take help of built-in data types)"""
# store = {9,"9.0"}
# print(store)

# #second way
store = {
    ("flaot",9.0),
    ("int",9)
}
print(store)