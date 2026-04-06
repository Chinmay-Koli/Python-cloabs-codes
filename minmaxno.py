def find_min_max(numbers):
    if len(numbers) == 0:
        return None, None  # Return None for both min and max if the tuple is empty
    
    minimum = maximum = numbers[0]  # Initialize minimum and maximum to the first element of the tuple

    for num in numbers[1:]:
        if num < minimum:
            minimum = num
        elif num > maximum:
            maximum = num

    return minimum, maximum

# Example tuple
numbers_tuple = (23, 56, 12, 67, 45, 90, 34)

minimum, maximum = find_min_max(numbers_tuple)

if minimum is not None and maximum is not None:
    print("The minimum number is:", minimum)
    print("The maximum number is:", maximum)
else:
    print("Tuple is empty.")
