# 1. The original tuple
colors = ("red", "green", "blue")

# 2. Convert to list
temp_list = list(colors)

# 3. Modify the list
temp_list[1] = "yellow"

# 4. Convert back to tuple
colors = tuple(temp_list)

print(colors) # Output: ('red', 'yellow', 'blue')