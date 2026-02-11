#calculator
num1 = float(input("enter first number:"))
operator = input("enter operator (+,-,/,*): ")
num2 = float(input("enter second number:"))

if operator == '+':
    result = num1+num2
    print("result is",result)
elif operator == '-':
    result = num1-num2
    print("result is",result)
elif operator == '*':
    result = num1*num2
    print("result is",result)
else:
    result= num1/num2
    print("result is",result)
    if num1 or num2 == 0:
        print("0")



