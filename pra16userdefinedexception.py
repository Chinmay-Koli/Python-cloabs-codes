# Define a custom exception class for incorrect password
class IncorrectPasswordError(Exception):
    pass

# Function to check the password
def check_password(password):
    # Define the correct password
    correct_password = "securepassword123"

    # Check if the provided password matches the correct password
    if password != correct_password:
        # If the password is incorrect, raise the custom exception
        raise IncorrectPasswordError("Incorrect password!")
    else:
        print("Password is correct!")

# Main program
if __name__ == "__main__":
    try:
        # Input password from the user
        password_attempt = input("Enter the password: ")
        
        # Check the password
        check_password(password_attempt)
    
    except IncorrectPasswordError as e:
        # Handle the custom exception
        print(e)
