def count_upper_lower_case(string):
    # Initialize counters for upper case and lower case letters
    upper_count = 0
    lower_count = 0

    # Iterate through each character in the string
    for char in string:
        # Check if the character is an upper case letter
        if char.isupper():
            upper_count += 1
        # Check if the character is a lower case letter
        elif char.islower():
            lower_count += 1

    return upper_count, lower_count

# Test the function
if __name__ == "__main__":
    input_string = input("Enter a string: ")
    upper_count, lower_count = count_upper_lower_case(input_string)
    print("Number of uppercase letters:", upper_count)
    print("Number of lowercase letters:", lower_count)
