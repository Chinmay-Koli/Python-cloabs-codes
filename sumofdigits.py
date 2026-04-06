def sum_of_digits(number):
    # Initialize sum
    total = 0
    
    # Iterate through each digit in the number
    while number > 0:
        # Extract the last digit
        digit = number % 10
        # Add the digit to the total sum
        total += digit
        # Remove the last digit from the number
        number //= 10
    
    return total

# Main program
if __name__ == "__main__":
    number = int(input("Enter a number: "))
    sum_digits = sum_of_digits(number)
    print("Sum of digits in the number:", sum_digits)
