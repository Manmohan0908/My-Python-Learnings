""" Create a new file “practice.txt” using python. Add the following data in it: 
Hi everyone
 we are learning File I/O
 using Java
I like programming in Java."""

# with open("practice.txt","w") as f:
#     f.write("Hi everyone\nwe are learning file I/O\n")
#     f.write("Using Java\nI like programming in Java")


""" WAF that replace all occurrences of “java” with “python” in above file."""
# def rep(o,w):
#     with open("practice.txt","r") as f:
#         data = f.read()
#     new  = data.replace(o,w)
#     with open("practice.txt","w") as f:
#         f.write(new)

# rep("Hi","Heloo")


""" Search if the word “learning” exists in the file or not. """
with open("practice.txt","r") as f:
    data = f.read()
    word ="hi" \
    "" \
    "" \
    ""
    #if(data.find("learning") != -1):     1 ye tarika or data.find(word)
        #print("exist")                       that we can use
    if(word in data):
        print("exist")
    else:
        print("not exist")