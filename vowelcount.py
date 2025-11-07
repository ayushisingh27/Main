print("enter a string:")
s=input().lower()
count=0
for c in s:
    if c in 'aeiou':
        count+=1
print("number of vowels in the string is:",count)
