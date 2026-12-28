def calculator():
    print("\n--- Interactive Calculator ---")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")

    choice = input("Enter your choice (1-4): ")

    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))

    if choice == "1":
        print("Result:", a + b)
    elif choice == "2":
        print("Result:", a - b)
    elif choice == "3":
        print("Result:", a * b)
    elif choice == "4":
        if b != 0:
            print("Result:", a / b)
        else:
            print("Cannot divide by zero!")
    else:
        print("Invalid choice!")


def unit_converter():
    print("\n--- Unit Converter ---")
    print("1. Kilometers to Miles")
    print("2. Miles to Kilometers")
    print("3. Celsius to Fahrenheit")
    print("4. Fahrenheit to Celsius")
    print("5. Kilograms to Pounds")
    print("6. Pounds to Kilograms")

    choice = input("Enter your choice (1-6): ")
    value = float(input("Enter value: "))

    if choice == "1":
        print("Miles:", value * 0.621371)
    elif choice == "2":
        print("Kilometers:", value / 0.621371)
    elif choice == "3":
        print("Fahrenheit:", (value * 9/5) + 32)
    elif choice == "4":
        print("Celsius:", (value - 32) * 5/9)
    elif choice == "5":
        print("Pounds:", value * 2.20462)
    elif choice == "6":
        print("Kilograms:", value / 2.20462)
    else:
        print("Invalid choice!")


while True:
    print("\n===== MAIN MENU =====")
    print("1. Calculator")
    print("2. Unit Converter")
    print("3. Exit")

    option = input("Choose an option: ")

    if option == "1":
        calculator()
    elif option == "2":
        unit_converter()
    elif option == "3":
        print("Thank you!")
        break
    else:
        print("Invalid option! Try again.")