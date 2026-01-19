#demonstrating sets and it's methods
s = {"hi", 3, True}
s.remove("hi")
print(s)#{True, 3}
s.add("hi")
s.add("hi")
print(s)# {True, 3, 'hi'}
# s.remove("hello")#Error 
s.discard("hi")
print(s)# {True, 3}
s.discard("hi")#no Error
print(s) #{True, 3}
# print(s.size()) # Error
print(len(s))#2
print("hi" in s)# False
print(True in s)# True
#s1 = {True, False, {6}}#Error : elements inside set's should be immutable
s1 = {True, False, "helloooo"}
s.update(s1)# s add's the data inside the s1 and neglects any duplicates.
print(s)# {False, True, 3, 'helloooo'}

