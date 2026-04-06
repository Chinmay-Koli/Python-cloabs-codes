def is_palindrome(number):
    # Convert the number to a string
    number_str = str(number)
    # Reverse the string
    reversed_number_str = number_str[::-1]
    # Check if the original string is equal to its reverse
    return number_str == reversed_number_str

# Main program
if __name__ == "__main__":
    number = input("Enter a number: ")
    if is_palindrome(number):
        print(f"{number} is a palindrome.")
    else:
        print(f"{number} is not a palindrome.")
