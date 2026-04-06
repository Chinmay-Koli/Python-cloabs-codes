# Create an empty set
my_set = set()

# Add members to the set
my_set.add(1)
my_set.add(2)
my_set.add(3)
my_set.add(4)

print("Original set:", my_set)

# Remove one item from the set
if len(my_set) > 0:
    item_removed = my_set.pop()  # Remove and return an arbitrary item from the set
    print("Item removed from set:", item_removed)
else:
    print("Set is empty.")

print("Updated set after removing one item:", my_set)

# Get the length of the set
print("Length of the set:", len(my_set))
