numbers = [32, 54, 66, 11, 77, 10, 90]

# (a) Remove items less than 20
numbers = [x for x in numbers if x >= 20]
print("After removing values < 20:", numbers)

# (b) Sort ascending and descending
asc = sorted(numbers)
desc = sorted(numbers, reverse=True)

print("Ascending order:", asc)
print("Descending order:", desc)

# (c) Average value
average = sum(numbers) / len(numbers)
print("Average value:", average)





