def sum_of_list(lst):
    # Initialize sum to 0
    total = 0
    # Iterate through each element in the list and add it to the sum
    for item in lst:
        total += item
    return total

def multiply_of_list(lst):
    # Initialize product to 1
    product = 1
    # Iterate through each element in the list and multiply it with the product
    for item in lst:
        product *= item
    return product

# Test the functions
if __name__ == "__main__":
    # Sample list
    sample_list = [1, 2, 3, 4, 5]

    # Sum of all items in the list
    sum_result = sum_of_list(sample_list)
    print("Sum of all items in the list:", sum_result)

    # Multiplication of all items in the list
    multiply_result = multiply_of_list(sample_list)
    print("Multiplication of all items in the list:", multiply_result)
