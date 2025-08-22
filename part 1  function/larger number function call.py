#3 Write a function to take two numbers as arguments and return the larger number.
def larger_number(num1, num2):
    if num1 > num2:
        return num1
    else:
        return num2

#function ko call kra:
    
print("larger number is:", larger_number(64,90))
print("larger number is:", larger_number(22,23))
        
