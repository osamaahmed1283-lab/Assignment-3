#2.Write a code to separate strings, numbers and Boolean data from the above list into separate lists.

student = ["Osama", 23, "AI Data science", True]

#Alag list banai hai

strings = []
numbers = []
booleans = []

for item in student:
    if type(item) == str:    #agar string hai
        strings.append(item)
    elif type(item) == int:  #agar number hai
        numbers.append(item)
    elif type(item) == bool:  # agar boolean hai
        booleans.append(item)

#Result.

print("strings list:", strings)
print("Number list:", numbers)
print("Booleans list:", booleans)


        
