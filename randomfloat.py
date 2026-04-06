import random

def generate_random_float():
    # Generate a random float between 5 and 50
    random_float = random.uniform(5, 50)
    return random_float

# Test the function
if __name__ == "__main__":
    random_float = generate_random_float()
    print("Random float between 5 and 50:", random_float)
