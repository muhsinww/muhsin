operators
# 1. union()
set1 = {"apple", "banana", "cherry"}
set2 = {1, 2, 3,"apple"}
# set3={5,2}
set4 = set1.union(set2)
#set4=set1|set2|set3
print(set4)

# 2.intersection()
x = {"apple", "banana", "cherry"}
y = {"google", "microsoft", "apple"}
z = x.intersection(y)
# z=x&y
print(z)
# morethan two sets
# x = {"a", "b", "c"}
y = {"c", "d", "e","b"}

# difference()
#

x = {"goggle", "microsoft", "apple","banana"}
y = {"apple", "banana", "cherry"}
z != x.difference(y)
# z=y-x
# print(z)

# symmetric_difference()
x ={"apple", "banana", "cherry","mango"}
y = {"google", "microsoft", "apple","mango"}
z = x.symmetric_difference(y)
print(z)