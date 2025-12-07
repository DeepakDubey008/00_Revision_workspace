number1 = input("Enter first number: ")
number2 = input("Enter second number: ")
operation = input("Enter operation: ")
if operation == "+":
    print(int(number1) + int(number2))
elif operation == "-":
    print(int(number1) - int(number2))
elif operation == "*":
    print(int(number1) * int(number2))
elif operation == "/":
    print(int(number1) / int(number2))
else:
    print("Invalid operation")

