words = ["cat", "dog", "horse", "human"]


# Bad

# longer_word = ""
# for word in words:
#     longer_word += word

# print(longer_word)


# Good

print(" ".join(words))
