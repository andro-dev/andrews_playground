#!/usr/bin/env python3.14
""" print("hello world!")

def sumsquares(nums):
    squares = (x*x for x in nums)
    total = sum(squares)
    return total

print(f"{sumsquares([x for x in range(2,50)]):,}")

print()
print(f"{sum([x**2 for x in range(2,50)]):,}")
 """


""" name = 'anton'

def f():
    global name
    name = name.upper()

print("before", name)    q
f()
print("after", name) """

x = 10

def func():
    global x
    # breakpoint()
    x = x + 1
    print(x)

func()


""" 
def bar(items):
    items = [4,5,6]    # Changes local `items` variable to point to a different object

b = [1, 2, 3]
bar(b)
print(b)       """          # [1, 2, 3]             # [1, 2, 3]

