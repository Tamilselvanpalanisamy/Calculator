def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "❌ Cannot divide by zero"
    return a / b

def power(a, b):
    return a ** b

def modulus(a, b):
    return a % b


operations = {
    "1": ("Addition", add),
    "2": ("Subtraction", subtract),
    "3": ("Multiplication", multiply),
    "4": ("Division", divide),
    "5": ("Power", power),
    "6": ("Modulus", modulus)
}


def get_number(message):
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("❌ Invalid input. Please enter a number.")


while True:
    print("\n====== ADVANCED CALCULATOR ======")
    for key, value in operations.items():
        print(f"{key}. {value[0]}")
    print("7. Exit")

    choice = input("Choose an operation (1-7): ")

    if choice == "7":
        print("Calculator exited successfully 👋")
        break

    if choice in operations:
        num1 = get_number("Enter first number: ")
        num2 = get_number("Enter second number: ")

        operation_name, operation_func = operations[choice]
        result = operation_func(num1, num2)

        print(f"✅ Result ({operation_name}): {result}")
    else:
        print("❌ Invalid choice. Please select 1 to 7.")
