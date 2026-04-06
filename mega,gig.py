# Function to convert bits to megabytes
def bits_to_megabytes(bits):
    megabytes = bits / (8 * 1024 * 1024)
    return megabytes

# Function to convert bits to gigabytes
def bits_to_gigabytes(bits):
    gigabytes = bits / (8 * 1024 * 1024 * 1024)
    return gigabytes

# Function to convert bits to terabytes
def bits_to_terabytes(bits):
    terabytes = bits / (8 * 1024 * 1024 * 1024 * 1024)
    return terabytes

# Get input from the user
bits = int(input("Enter the number of bits: "))

# Convert bits to megabytes, gigabytes, and terabytes
megabytes = bits_to_megabytes(bits)
gigabytes = bits_to_gigabytes(bits)
terabytes = bits_to_terabytes(bits)

# Display the results
print("Bits:", bits)
print("Megabytes:", megabytes)
print("Gigabytes:", gigabytes)
print("Terabytes:", terabytes)
