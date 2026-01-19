a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
print(a.intersection(b))# 3, 4
print(a.union(b))# 1, 2, 3, 4, 5, 6
print(a.difference(b))# a-b 1, 2
print(b.difference(a))# b-a 5, 6
print(a.symmetric_difference(b))# a-b U b-a => 1, 2, 5, 6
a = a.intersection(b)
print(a.issubset(b))# True
print (b.issuperset(a))# True
print({1,3}.issubset({1, 2, 4}))# False
print({44, "hi"}.isdisjoint({1, 2}))# true 
