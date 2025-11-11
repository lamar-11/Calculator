choice = input("choice the [*,/,+,-]\n")

if choice == "*" :
   number1= int(input("Enter the first number:"))
   number2= int(input("Enter the second number:"))

   total= number1 * number2
   print(f"{number1} * {number2} = {total}")

elif choice == "/" :
    number1= int(input("Enter the first number:"))
    number2= int(input("Enter the second number:"))

    total= number1 / number2
    print(f"{number1} / {number2} = {total}")

elif choice == "+" :
    number1= int(input("Enter the first number:"))
    number2= int(input("Enter the second number:"))

    total= number1 + number2
    print(f"{number1} + {number2} = {total}")

elif choice == "-" :
    number1= int(input("Enter the first number:"))
    number2= int(input("Enter the second number:"))

    total= number1 - number2
    print(f"{number1} - {number2} = {total}")

else :
    print("Invalid")
