sample_data = [{"V": "S001"}, {"V": "S002"}, {"VI": "S001"}, {"VI": "S005"}, {"VII": "S005"}, {"V": "S009"}, {"VIII": "S007"}]

# Extract all values from the list of dictionaries
values = [value for item in sample_data for value in item.values()]

# Convert the list to a set to get unique values
unique_values = set(values)

# Print unique values
print("Unique values in the dictionary:")
for value in unique_values:
    print(value)
