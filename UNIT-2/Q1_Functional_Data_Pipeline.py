# Name: Shaumadeep Jana
# Roll Number: ERP-RU-25-11341
# Unit: 2
# Question Number: 2.2

operations = 0  # Global operation counter

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

def factorial(n):
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    if n <= 1:
        return 1
    return n * factorial(n - 1)

def recursive_sum(values):
    if not values:
        return 0
    return values[0] + recursive_sum(values[1:])

def recursive_binary_search(values, target, low=0, high=None):
    if high is None:
        high = len(values) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if values[mid] == target:
        return mid
    if target < values[mid]:
        return recursive_binary_search(values, target, low, mid - 1)
    return recursive_binary_search(values, target, mid + 1, high)

def greet(name="Student"):
    global operations
    operations += 1
    print("Hello,", name)

def show_details(name, course):
    global operations
    operations += 1
    print(f"Name: {name}, Course: {course}")

def main():
    global operations
    while True:
        print("\n1. Fibonacci  2. Factorial  3. Recursive list sum")
        print("4. Binary search  5. Data pipeline  6. Scope demo  0. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            n = int(input("Enter n (0-20): "))
            if 0 <= n <= 20:
                print("Fibonacci:", [fibonacci(i) for i in range(n)])
            else:
                print("Please enter a value from 0 to 20.")
        elif choice == "2":
            print("Factorial:", factorial(int(input("Enter a non-negative number: "))))
        elif choice == "3":
            values = list(map(int, input("Enter numbers separated by spaces: ").split()))
            print("Recursive sum:", recursive_sum(values))
        elif choice == "4":
            values = sorted(map(int, input("Enter numbers separated by spaces: ").split()))
            target = int(input("Enter target: "))
            print("Sorted list:", values)
            print("Index:", recursive_binary_search(values, target))
        elif choice == "5":
            values = list(map(float, input("Enter numbers separated by spaces: ").split()))
            cleaned = list(filter(lambda x: x >= 0, values))
            evens = list(filter(lambda x: x % 2 == 0, map(int, cleaned)))
            discounted = list(map(lambda x: round(x * 0.90, 2), cleaned))
            squared = list(map(lambda x: round(x ** 2, 2), cleaned))
            print("After removing negatives:", cleaned)
            print("Even values:", evens)
            print("Values after 10% discount:", discounted)
            print("Squared values:", squared)
        elif choice == "6":
            greet()
            greet(name=input("Enter your name: "))
            show_details(course="Python", name="Student")  # Keyword arguments
            print("Global operation count:", operations)
        elif choice == "0":
            print("Program closed.")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
