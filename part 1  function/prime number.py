#10.Write a function that evaluates if an input number is prime.
def is_prime(n):
    
    if n <= 1:  #prime number 1 se chota ya equal nhi hota
        
        return False
    for i in range(2, n):  #2 se n_1 tk check karenge 
        
        if n % i == 0:      # agar divide ho gya tw prime nhi hai
            return False
        
        return True        #warna prime hai

# Example

num = int(input("Enter a numer:" ))

#function

if is_prime(num):
    print(num, "is a prime number")
else:
    print(num, "is Not a prime number")
    
        
