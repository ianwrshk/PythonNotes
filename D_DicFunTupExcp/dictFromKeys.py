#initializing the dictionary by using fromKeys method (by using only keys)
d = dict.fromkeys(["key1", "key2", 3, True])#without any default value None takes that place
print(d)#{'key1': None, 'key2': None, 3: None, True: None}
d = dict.fromkeys(["key1", "key2", 3, True], "defaultValue")
print(d)#{'key1': 'defaultValue', 'key2': 'defaultValue', 3: 'defaultValue', True: 'defaultValue'}
