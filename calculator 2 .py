print("="*60)
print("Welcome to calculator")
print("="*60)

num1 = int(input("enter first number: "))
operator = input("enter operator(+,-,*,/) : ")
num2 = int(input("enter second number: "))

if operator == "+":
    print(num1+num2)
elif operator == "-":
    print(num1-num2)
elif operator == "*":
    print(num1*num2)
elif operator == "/":
    print(num1/num2 if num2 != 0 else print("cant divide by zero"))
else:
    print("Invalid operator")

