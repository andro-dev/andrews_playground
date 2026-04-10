peter = 0
muira = 1

print(peter, muira)


# Bad: Using a temp variable

# temp = muira
# muira = peter
# peter = temp

# print(peter, muira)


# Good: Tuple Unpacking

peter, muira = muira, peter

print(peter, muira)
