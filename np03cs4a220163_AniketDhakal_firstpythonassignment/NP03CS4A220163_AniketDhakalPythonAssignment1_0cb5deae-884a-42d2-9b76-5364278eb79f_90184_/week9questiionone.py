while True:
    try:
        A = int(input("Enter value A: "))
        B = int(input("Enter value B: "))
        result = A / B
        print(f"{A} divided by {B} is {result}")
        break
    except ValueError:
        print("Invalid input. Please enter an integer value.")
    except ZeroDivisionError:
        print("Cannot divide by zero. Please enter a non-zero value for B.")