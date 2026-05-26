#dictionary
car = {"brand": "Ford","color": "red","year": 1961}

# 1.pop() - removes a specific key
car.pop("brand")
print("After pop():",car)

# Recreate dictionary for next examples
car = {"brand": "Ford",: "red", "year": 1961}

# 2. popitem() - removes last inserted item
car.popitem()
print("After popitem():", car)

# 3. del - deletes the whole dictionary
car = {"brand": "Ford", "color": "red","year": 1961}

del car
#print car - it  would cause an error because car is deleted

# 4. clear() - removes all items
car = {"brand": "Ford","color": "red","year": 1961}
car.clear()
print("After clear():", car)