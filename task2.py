import math
try:
    # Take user input
    num = float(input("Enter a number: "))

    # use square root , logarithm , and sine function
    sqrt_val = math.sqrt(num)
    log_val = math.log(num)
    sine_val = math.sin(num)
    print(f"\nNumber: {num}")
    print(f"Square root: {sqrt_val}")
    print(f"Natural logarithm: {log_val}")
    print(f"Sine (in radians): {sine_val}")

except ValueError as e:
    print(f"Error: {e}. Please enter a valid positive number.")
except Exception as e:
    print(f"Unexpected error: {e}")
