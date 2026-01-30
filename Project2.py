#Password Generator 
import random
import string

passwordlen = int(input("Enter your password length :"))
charvalue = string.ascii_letters + string.digits + string.punctuation
"""password = ""
for i in range(passwordlen):
    password += random.choice(charvalue)

print(password)"""

#another method to do this
#list comprehension [ function for i in range(n)]
password ="".join([random.choice(charvalue) for i in range(passwordlen)])
print(password)