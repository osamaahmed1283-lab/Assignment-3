#4.Write a function to take three numbers as argument and return the largest number.


def larger_number(num1,num2,num3):
    if num1 >= num2 and num1 >= num3:
        return num1
    elif num2 >= num1 and num2 >= num3:
        return num2
    else:
        return num3
    
#function call kra:

print("larger number is:", larger_number(2, 4, 6))
print("larger number is:", larger_number(1, 1, 1))
print("larger number is:", larger_number(20, 40, 60))
