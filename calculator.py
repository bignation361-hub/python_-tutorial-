num1 = float (input("Enter first number:"))
operator = input("Enter operator (+,-,*,/):")
num2 = float (input("enter second number:"))

if operator == "+":
    result = num1 + num2
elif operator == "-":
    result = num1 - num2
elif operator == "*":
    result = num1 * num2
elif operator == "/":
    if num2 < num1:
        result = num1 / num2
    else: 
        result = "Error"          

    