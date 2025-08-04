def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: Division by zero!"
    return a / b

operations = {
    '1': ('Addition', add),
    '2': ('Subtraction', subtract),
    '3': ('Multiplication', multiply),
    '4': ('Division', divide),
    '5': ('Exit', None)
}

def get_number_input(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number.")

def main():
    while True:
        print("\n--- Calculator Menu ---")
        for key, (name, _) in operations.items():
            print(f"{key}. {name}")
        
        choice = input("Choose an operation (1-5): ")

        if choice == '5':
            print("Exiting calculator. Have a great day!")
            break

        if choice in operations:
            num1 = get_number_input("Enter the first number: ")
            num2 = get_number_input("Enter the second number: ")

            operation_name, operation_func = operations[choice]
            result = operation_func(num1, num2)

            print(f"{operation_name}: {num1} and {num2} => Result: {result}")
        else:
            print("Invalid selection. Please try again.")

if __name__ == "__main__":
    main()
