# casting record to specified types
# providing following types to be uses for type conversion: [str, int, float]
types = [str, int, float]

# this is a list of strings, we want to convert the second and third elements to int and float respectively
row = ['GOOG', '100', '490.1'] 
print("Before type conversion:", row)    # Before type conversion: ['GOOG', '100', '490.1'] - note that the second and third elements are strings, not numbers

# apply type conversion(casting) to the row
# zip() creates an iterator that aggregates elements from each of the iterables (types and row) and returns tuples of corresponding elements. The list comprehension applies each function in types to the corresponding value in row, effectively converting the string '100' to the integer 100 and the string '490.1' to the float 490.1.
row = [func(val) for func, val in zip(types, row)] 
print("After type conversion:", row)    # After type conversion: ['GOOG', 100, 490.1] - note that the second and third elements are now of type int and float respectively, not strings


