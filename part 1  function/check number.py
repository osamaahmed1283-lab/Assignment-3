#2 Write a function that takes a number as argument and check if a given number is positive, negative or zero.

def check_number(num):
    if num > 0 :
        print("Number is positive")
    elif num < 0 :
        print ("Number is negative.")
    else:
        print("Number is zero")

#call function

check_number(0)
check_number(32)
check_number(-2)
