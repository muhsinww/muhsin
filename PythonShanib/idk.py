x = {"apple", "banana", "cherry", "grape"}
x.discard("xyz")  # no error even if item not found
print(x)

x = {"apple", "banana", "xyz", "grape"}
x.pop()
print(x)

x = {"apple", "banana", "cherry"}
x.clear()
print(x)