import math

# Напише код на метод, който приема като апраметър име на текстов файл, прочита съдържанието на файла и го връща като str
# file_path = 'hello.txt'

# try:
#     with open('D:/python/uprajneniq/hello.txt','r') as file:
#         file_content = file.read()
#         print(file_content)
# except FileNotFoundError:
#     print(f"File {file_path} not found .")
# except Exception as e:
#     print(f"An error occured: {e}.")
    
# Напишете програма, която прочита от конзолата цяло положително число и отпечатва на конзолата корен квадратен от това число.
# Ако числото е отрицателно и/или невалидно, да се изпише Invalid Number
# Във всички случаи накрая да се изпише Goodbye

# num = int(input("Input number: "))

# try:
#     if num < 0:
#         raise ValueError
#     numSqrt = math.sqrt(num)
#     print(numSqrt)
# except ValueError:
#     print("Invalid Number")
# finally:
#     print("Goodbye.")

# Калкулатор с различни типове грешки в програма, която чете две стойности (числа или текст), чете оператор + - * / 
# и се опитва да изпълни операцията
try:
    result = 0
    a = float(input("Input 1st number: "))
    b = float(input("Input 2nd number: "))
    operator = input("Select operator(+,-,*,/): ")

    if operator == "+":
        result = a+b
    elif operator == "-":
        result = a-b
    elif operator == "*":
        result = a*b
    elif operator == "/":
        if b == 0:
            raise ZeroDivisionError("You cannot divide by zero.")
        result = a/b
    else:
        raise ValueError("Invalid operator.")
    print(f"Result: {result}")

except ValueError as ve:
    print(f"Error: {ve}")
except ZeroDivisionError as zde:
    print(f"Error: {zde}")
except Exception as e:
    print("Unknown error")