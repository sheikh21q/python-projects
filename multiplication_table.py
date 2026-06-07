print("Multiplication Table")
number= int(input("Enter a number: "))
for a in range(1, 13):
    result=number* a
    print(str(number) + " * " + str(a) +" = " + str(result))