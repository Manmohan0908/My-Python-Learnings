# WAF to print the length of a list. ( list is the parameter)
ls = [1,2,3,"pp","yy"]

def lelist(a):
    print(len(a))

#lelist(ls)

# WAF to print the elements of a list in a single line. ( list is the parameter)
def ellist(ls):
    for el in ls:
        print(el,end=" ")
        

ellist(ls)