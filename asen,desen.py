# Sample dictionary
my_dict = {'a': 5, 'b': 3, 'c': 8, 'd': 1}

# Sorting dictionary by values in ascending order
sorted_asc = dict(sorted(my_dict.items(), key=lambda item: item[1]))

print("Dictionary sorted by values in ascending order:")
print(sorted_asc)

# Sorting dictionary by values in descending order
sorted_desc = dict(sorted(my_dict.items(), key=lambda item: item[1], reverse=True))

print("\nDictionary sorted by values in descending order:")
print(sorted_desc)
