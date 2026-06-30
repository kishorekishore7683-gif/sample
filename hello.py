from functools import reduce
numbers = [1, 2, 3, 4, 5] # Original list
doubled = list(map(lambda x: x * 2, numbers)) # Double elements using map
print("Doubled list:", doubled)
total = reduce(lambda a, b: a + b, numbers)  # Find sum usimg reduce
print("Sum of list elements:", total)
