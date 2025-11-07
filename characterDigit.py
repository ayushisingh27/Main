print("enter a charcter: ")
ch=input()
if ch.islower():
    print(ch," is in lowercase")
elif ch.isupper():
    print(ch," is upper case")
elif ch.isdigit():
    print(ch," is a digit")
else:
    print(ch," is a special character")
