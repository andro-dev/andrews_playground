true_value = "aaa"  # truthy
false_value = []  # falsey
none_value = None


# Bad:

# if true_value == True:
#     print("truthy")

# if false_value == False:
#     print("falsy")


# Good:

if true_value:
    print("truthy")

if not false_value:
    print("falsy")

if none_value is None:
    print(None)
