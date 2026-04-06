def find_largest_smallest(numbers):
    if len(numbers) == 0:
        return None, None  # Return None for both largest and smallest if the list is empty
    
    smallest = largest = numbers[0]  # Initialize smallest and largest to the first element of the list

    for num in numbers[1:]:
        if num < smallest:
            smallest = num
        elif num > largest:
            largest = num

    return largest, smallest

# Example list
numbers = [23, 56, 12, 67, 45, 90, 34]

largest, smallest = find_largest_smallest(numbers)

if largest is not None and smallest is not None:
    print("The largest number is:", largest)
    print("The smallest number is:", smallest)
else:
    print("List is empty.")
