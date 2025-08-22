##5.Write a function to take user’s age as argument and return the message from the function whether he is minor, adult or senior citizen:
##a.Minor age is less than 18.
##b.Adult age is greater than 18 and less than 60
##c.Senior citizen age is greater than 60

def check_age(age):
    if age < 18:
        return "you ara a minor"
    elif age >= 18 and age < 60:
        return "you ara a adult"
    else:
        return "you ara a senior citizen"

#function ko test kra:    

print(check_age(12))
print(check_age(84))
print(check_age(19))
