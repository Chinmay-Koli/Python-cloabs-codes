import numpy as np

def perform_operations(matrix1, matrix2):
    # Addition
    add_result = np.add(matrix1, matrix2)

    # Subtraction
    sub_result = np.subtract(matrix1, matrix2)

    # Multiplication
    mul_result = np.matmul(matrix1, matrix2)

    # Division
    # Note: Division of matrices is not as straightforward as addition, subtraction, and multiplication.
    # It requires the concept of matrix inverse or pseudo-inverse, which is not always defined.
    # For the sake of simplicity, let's skip division for now.
    div_result = None

    return add_result, sub_result, mul_result, div_result

# Test the function
if __name__ == "__main__":
    # Create two matrices
    matrix1 = np.array([[1, 2], [3, 4]])
    matrix2 = np.array([[5, 6], [7, 8]])

    # Perform operations
    add_result, sub_result, mul_result, div_result = perform_operations(matrix1, matrix2)

    # Print results
    print("Matrix 1:")
    print(matrix1)
    print("\nMatrix 2:")
    print(matrix2)
    print("\nAddition Result:")
    print(add_result)
    print("\nSubtraction Result:")
    print(sub_result)
    print("\nMultiplication Result:")
    print(mul_result)
    if div_result is not None:
        print("\nDivision Result:")
        print(div_result)
    else:
        print("\nDivision operation is not defined for these matrices.")
