import math
#calculator, which keeps the previous results in memory

print("Enter the numbers you'd like to use")
num1 = float(input())
num2 = float(input())

total = 0
history = []

while True:
    print("Select an operation (add, subtract, multiply, divide)")
    operation = str(input())
    if operation == "add":
        total = num1 + num2
    elif operation == "subtract":
        total = num1 - num2
    elif operation == "multiply":
        total = num1 * num2
    elif operation == "divide":
        total = num1 / num2
    else:
        print("Error. Input valid operation")
        continue
    total = round(total, 4)
    print(f"Total: {total}")
    history.append(total)
    print(f"History: {history}")

    print("Would you like to continue? The first number will be the same as the total (yes/no)")
    yn = str(input())
    if yn == "yes":
        print("Do you want to clear the total?")
        answer = str(input())
        if answer == "yes":
            num1 = float(input("Please input the first number: "))

        elif answer =="no":
            num1 = total
            
        total = 0
        num2 = float(input("Please input the second number:"))
    elif yn == "no":
        print("Goodbye!")
        break 
