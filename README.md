
********************Task 1: Calculate Factorial Using a Function****************************************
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

-> above code I try to calculate a factorial value of any no. 
-> first of this code try to handle exception when user input any a string value then program handle by **try and except** 
-> Now take a input by user and create a function of factorial and pass the argument which user input 
-> and for loop iteration inside function , iteration goes till **n value**
-> if user input string value then exception block handle the error and show message **Please enter valid number**


******************Task 2: Using the Math Module for Calculations******************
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
    
-> in above code i user some predefine Function and perform some operation like sqaure root, logarithm value, and sine value
-> first of I have to import math library where all predefine function defined
-> take a input by user and convert as a float value
-> the use predifined fuction like sqaure root, logarithm value, and sine value
-> then print it all function output

