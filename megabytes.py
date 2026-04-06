def bits_to_megabytes(bits):
    bytes = bits / 8
    kilobytes = bytes / 1024
    megabytes = kilobytes / 1024
    return megabytes

def bits_to_gigabytes(bits):
    megabytes = bits_to_megabytes(bits)
    gigabytes = megabytes / 1024
    return gigabytes

def bits_to_terabytes(bits):
    gigabytes = bits_to_gigabytes(bits)
    terabytes = gigabytes / 1024
    return terabytes

# Main program
if __name__ == "__main__":
    bits = float(input("Enter number of bits: "))
    megabytes = bits_to_megabytes(bits)
    gigabytes = bits_to_gigabytes(bits)
    terabytes = bits_to_terabytes(bits)

    print(f"{bits} bits is equal to:")
    print(f"{megabytes:.2f} megabytes")
    print(f"{gigabytes:.2f} gigabytes")
    print(f"{terabytes:.2f} terabytes")
