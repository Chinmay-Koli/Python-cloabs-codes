def highest_3_values(dictionary):
    # Sort the dictionary based on values in descending order
    sorted_dict = sorted(dictionary.items(), key=lambda x: x[1], reverse=True)
    
    # Extract the top 3 values
    top_3_values = sorted_dict[:3]

    return top_3_values

# Test the function
if __name__ == "__main__":
    # Sample dictionary
    sample_dict = {'a': 10, 'b': 30, 'c': 20, 'd': 50, 'e': 40}

    # Find the highest 3 values
    highest_values = highest_3_values(sample_dict)

    # Print the highest 3 values
    print("Highest 3 values in the dictionary:")
    for item in highest_values:
        print(item[0], ":", item[1])
