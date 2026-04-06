import math
# task 1 check prime number
def check_prime(n):
    if n < 2: 
        return False
    if n == 2: 
        return True
    if n % 2 == 0: 
        return False
    
    # Check factors up to the square root
    limit = math.isqrt(n)
    for i in range(3, limit + 1, 2):
        if n % i == 0:
            return False
    return True

print("Prime Checker (Type 'stop' to quit)")

while True:
    entry = input("Number: ").strip().lower()

    if entry == "stop":
        print("Done.")
        break

    try:
        num = int(entry)
        if check_prime(num):
            print(num, "is prime")
        else:
            print(num, "is not prime")
    except ValueError:
        print("Please enter a valid number.")
# task 2 largest number
def find_max(arr):
    if not arr:
        return None
    
    current_max = arr[0]
    for num in arr[1:]:
        if num > current_max:
            current_max = num
    return current_max

print("Largest Number Finder")
print("Enter numbers separated by spaces (or type 'stop' to quit)")

while True:
    entry = input("\nEnter numbers: ").strip().lower()

    if entry == "stop":
        print("Done.")
        break

    try:
        # Convert the string of numbers into a list of integers
        # Example: "42 17 89" becomes [42, 17, 89]
        data = [int(x) for x in entry.split()]
        
        result = find_max(data)
        
        if result is not None:
            print("Largest:", result)
        else:
            print("Please enter at least one number.")
            
    except ValueError:
        print("Please enter numbers only.")
task 3 calculater
def add(x, y): return x + y
def subtract(x, y): return x - y
def multiply(x, y): return x * y
def power(x, y): return x ** y
def divide(x, y): return x / y if y != 0 else "Error: Division by zero"

def calculator():
    operations = {
        "+": add, "-": subtract, "*": multiply, "/": divide, "^": power
    }

    print("--- Simple Calculator ---")
    print("Type 'stop' or 'q' at any time to exit.")

    while True:
        try:
            # 1. Get First Number
            val1 = input("\nFirst number: ").strip().lower()
            if val1 in ['stop', 'q']: break
            num1 = float(val1)

            # 2. Get Operator
            op = input("Operator (+, -, *, /, ^): ").strip().lower()
            if op in ['stop', 'q']: break
            if op not in operations:
                print("Invalid operator.")
                continue

            # 3. Get Second Number
            val2 = input("Second number: ").strip().lower()
            if val2 in ['stop', 'q']: break
            num2 = float(val2)

            # 4. Calculate and Display
            result = operations[op](num1, num2)
            print(f"Result: {result}")

        except ValueError:
            print("Invalid input. Please enter a number.")

    print("Program stopped. Goodbye!")

if __name__ == "__main__":
    calculator()
