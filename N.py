""" WAP to enter marks of 3 subjects from the user and store them in a dictionary. Start with
 an empty dictionary & add one by one. Use subject name as key & marks as value"""
submarks = {}
submarks.update({"physics": int(input("Enter phy marks : "))})
submarks.update({"chamestry": int(input("Enter phy marks : "))})
submarks.update({"math": int(input("Enter phy marks : "))})

print(submarks)