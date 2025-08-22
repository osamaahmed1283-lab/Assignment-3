#6.Write a function to take integer as argument and check if it is even or odd.
def check_Even_odd(num):
    
    if num % 2 == 0:
        
        return "The number is Even"
    else:
        return "The number is odd"

#function ko check kra:
    
print(check_Even_odd(12))
print(check_Even_odd(3))
    
