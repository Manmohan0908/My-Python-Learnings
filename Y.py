#From a file containing numbers separated by comma, 
# print the count of even numbers.
with open("practice.txt","r") as f:
    data = f.read()
    list = data.split(",")
    print(list)
    count = 0
    for i in list:
        if(int(i)%2 == 0):
            print("Even",i)
            count += 1
        else:
            print("odd",i)
    print("evens no.",count)