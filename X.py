""" WAF to find in which line of the file does the word “learning”occur 
 first. Print -1 if word not found."""
def wd_fd(word):
    n = 1
    data = True
    with open("practice.txt","r") as f:
        while data:
            data = f.readline()
            if(word in data):
                print(n)
                return
            n += 1
    return -1



print(wd_fd("Heloo"))