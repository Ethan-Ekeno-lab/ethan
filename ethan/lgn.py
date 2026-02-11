first = int(input("enter first number:"))
second = int(input("enter second number:"))
third = int(input("enter third number:"))

if first > second and first > third:
    print(first, "is the greatest number")
elif second > first and second > third:
    print(second,"is the greatest number")
else:
    print(third, "is the greatest number")