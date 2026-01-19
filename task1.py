
try:
    num = int(input("Enter a number: "))
    def factorial(n):
        result = 1
        for i in range(1, n + 1):
            result *= i
        return result
    print(f"Factorial of {num} is: {factorial(num)}")
except ValueError as e:
    print(f"Error: {e}. Please enter a valid number.")
