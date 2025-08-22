##3.Create a list [“apple”, “raspberry”, “pineapple”, “cherry”]. 
##a.How can you check if apple is present in the list and get the index of the element (if present)
##b.Now replace the raspberry and pineapple with orange.
##c.Insert “apricot” at index 2.
##d.Extend the resulting list with items “car”, “bike”, “aeroplane”.

fruits = ["apple", "rasberry", "pineapple", "cherry"]

#(a)

if "apple" in fruits:
    print("Apple found at index:", fruits.index("apple"))
else:
    print("Apple not found")

#(b)

fruits[1:3] = ["orange"]
print("After replace:", fruits)

#(c)

fruits.insert(2, "apricot")
print("After insert:", fruits)

#(d)

fruits.extend(["car", "bike", "aeroplane"])
print("final list:", fruits)
    
