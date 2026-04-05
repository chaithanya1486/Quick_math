def calculator():
    print("Welcome to the CLI Calculator")
    print("Select operation:")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")

    choice = input("Enter choice (1/2/3/4): ")

    numbers = input("Enter numbers separated by spaces: ")
    num_list = [float(num) for num in numbers.split()]

    if choice == '1':
        result = sum(num_list)
        print(f"Result: {result}")
    elif choice == '2':
        result = num_list[0]
        for num in num_list[1:]:
            result -= num
        print(f"Result: {result}")
    elif choice == '3':
        result = 1
        for num in num_list:
            result *= num
        print(f"Result: {result}")
    elif choice == '4':
        result = num_list[0]
        for num in num_list[1:]:
            if num != 0:
                result /= num
            else:
                print("Error: Division by zero is not allowed.")
                return
        print(f"Result: {result}")
    else:
        print("Invalid input. Please select a valid option.")
        
calculator()
