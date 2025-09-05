def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y
def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error! Division by zero."
    return x / y

def decimal_to_binary(num):
    return bin(num).replace("0b", "")

def binary_to_decimal(num):
    return int(num, 2)
print("Select operation:")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")
print("5. Decimal to Binary")
print("6. Binary to Decimal")
print("7. Hexa Number")

choice = input("Enter choice (1/2/3/4/5/6/7): ")

if choice in ['1', '2', '3', '4']:
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    if choice == '1':
        print("Result:", add(num1, num2))
    elif choice == '2':
        print("Result:", subtract(num1, num2))
    elif choice == '3':
        print("Result:", multiply(num1, num2))
    elif choice == '4':
        print("Result:", divide(num1, num2))

elif choice == '5':
    num = int(input("Enter decimal number: "))
    print("Binary:", decimal_to_binary(num))

elif choice == '6':
    num = input("Enter binary number: ")
    print("Decimal:", binary_to_decimal(num))
    
elif choice == '7':
    num = int(input("Enter decimal number: "))
    print("Binary:", decimal_to_binary(num))

else:
    print("Invalid input")
