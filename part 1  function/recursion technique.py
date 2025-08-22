#11.Write a function to compute factorial of a given number using recursion technique.
def factorial(n):
    
    if n <= 1:
        return 1
    
    else:
        return n * factorial(n - 1)
    
#Example
    

num = int(input("Enter a number: "))
print(f"factorial of {num} is: {factorial(num)}")
    
