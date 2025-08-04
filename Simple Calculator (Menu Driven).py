def calculator():
    while True:
        print("\n1. Add\n2. Subtract\n3. Multiply\n4. Divide\n5. Exit")
        ch = input("Enter choice: ")

        if ch == "5":
            break

        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

        if ch == "1":
            print("Result:", a + b)
        elif ch == "2":
            print("Result:", a - b)
        elif ch == "3":
            print("Result:", a * b)
        elif ch == "4":
            if b == 0:
                print("Error: Divide by zero")
            else:
                print("Result:", a / b)
        else:
            print("Invalid choice")

calculator()
