print("Simple Calculator")
while True:
    try:
     num1=float(input("Enter first number: "))
     opp= input("Enter operator (+, -, *, /): ") 
     num2=float(input("Enter second number: "))
     
    except:
        print("Please enter a valid number.")
        continue
    if opp == "+":
     result=num1+num2
  
    elif opp == "-":
     result=num1-num2
    elif opp == "*":
     result=num1*num2
    elif opp == "/":
     if num2 !=0:
      result=num1/num2
     else :
      print("Error: Division by zero is not allowed.")
    else:
     print("Invalid operator. Please use +, -, *, or /.")   
    print("Result: " + str(result))

