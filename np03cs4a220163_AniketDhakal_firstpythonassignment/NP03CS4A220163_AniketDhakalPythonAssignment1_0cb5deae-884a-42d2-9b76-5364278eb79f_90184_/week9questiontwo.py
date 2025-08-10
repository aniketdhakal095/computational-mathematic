numbers = [2, 4, 6, 8, 10, 12]
while True:
    try:
        index = int(input("Enter an index: "))
        value = numbers[index]
        print(f"The value at index {index} is {value}")
        break
    except ValueError:
        print("Invalid input. Please enter an integer value.")
    except IndexError:
        print(f"Index {index} is out of range. Please enter an index between 0 and {len(numbers)-1}.")