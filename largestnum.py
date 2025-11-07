print("enter first number: ")
a=int(input())
print("enter second number: ")
b=int(input())
print("enter third number:")
c=int(input())
if a>=b and a>c:
    print(a," is biggest number")
elif b>=a and b>=c:
    print(b," is biggest number")
else:
    print(c," is biggest number")