def calculator():
  try: 
    num1 = float(input("Enter first number: "))
    operator = input("Enter operator (+, -, *, /, %): ").strip()
    num2 = float(input("Enter second number: "))
    if operator == "+":
      result = num1 + num2
      print(f"Result: {num1} + {num2} = {result}")
    elif operator == "-":
      result = num1 - num2
      print(f"Result: {num1} - {num2} = {result}")
    elif operator == "*":
      result = num1 * num2
      print(f"Result: {num1} * {num2} = {result}")
    elif operator == "/":
      if num2 == 0:
        print("Error: Division by zero is not allowed!")
      else:
        result = num1 / num2
        print(f"Result: {num1} / {num2} = {result}")
    elif operator == "%":
      if num2 == 0:
        print("Error: Modulo by zero is not allowed!")
      else:
        result = num1 % num2
        print(f"Result: {num1} % {num2} = {result}")
    else:
      print("Invalid operator! Please use +, -, *, /, or %.")
  except ValueError:
    print("Please enter valid numeric values.")
calculator()
