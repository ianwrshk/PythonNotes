# Demonstrating usage of set() for creating empty set and converting list to set.
s = {}
# s.add("hi")# ERR
print(type(s))# dict
s = {1, 2}
print(type(s))# set
s = set()
print(s, type(s))# {} set
print(set(["this", "is a list", True]))# {"this", "is a list", True}
