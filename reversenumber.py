def reverse_number(number):
    # Convert the number to a string and reverse it
    reversed_number_str = str(number)[::-1]
    # Convert the reversed string back to an integer
    reversed_number = int(reversed_number_str)
    return reversed_number

# Test the function
if __name__ == "__main__":
    number = int(input("Enter a number: "))
    reversed_number = reverse_number(number)
    print("Reversed number:", reversed_number)
