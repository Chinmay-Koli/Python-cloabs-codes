def create_matrix(rows, cols):
    matrix = []
    for i in range(rows):
        row = []
        for j in range(cols):
            element = float(input(f"Enter element at position ({i + 1}, {j + 1}): "))
            row.append(element)
        matrix.append(row)
    return matrix

def print_matrix(matrix):
    for row in matrix:
        print(row)

def add_matrices(matrix1, matrix2):
    result = []
    for i in range(len(matrix1)):
        row = []
        for j in range(len(matrix1[0])):
            row.append(matrix1[i][j] + matrix2[i][j])
        result.append(row)
    return result

def subtract_matrices(matrix1, matrix2):
    result = []
    for i in range(len(matrix1)):
        row = []
        for j in range(len(matrix1[0])):
            row.append(matrix1[i][j] - matrix2[i][j])
        result.append(row)
    return result

def multiply_matrices(matrix1, matrix2):
    result = []
    for i in range(len(matrix1)):
        row = []
        for j in range(len(matrix2[0])):
            element = 0
            for k in range(len(matrix2)):
                element += matrix1[i][k] * matrix2[k][j]
            row.append(element)
        result.append(row)
    return result

def divide_matrices(matrix1, matrix2):
    result = []
    for i in range(len(matrix1)):
        row = []
        for j in range(len(matrix1[0])):
            row.append(matrix1[i][j] / matrix2[i][j])
        result.append(row)
    return result

def main():
    rows = int(input("Enter the number of rows for matrices: "))
    cols = int(input("Enter the number of columns for matrices: "))

    print("Enter elements for matrix 1:")
    matrix1 = create_matrix(rows, cols)

    print("Enter elements for matrix 2:")
    matrix2 = create_matrix(rows, cols)

    print("\nMatrix 1:")
    print_matrix(matrix1)
    print("\nMatrix 2:")
    print_matrix(matrix2)

    print("\nAddition of matrices:")
    print_matrix(add_matrices(matrix1, matrix2))

    print("\nSubtraction of matrices:")
    print_matrix(subtract_matrices(matrix1, matrix2))

    print("\nMultiplication of matrices:")
    print_matrix(multiply_matrices(matrix1, matrix2))

    print("\nDivision of matrices:")
    print_matrix(divide_matrices(matrix1, matrix2))

if __name__ == "__main__":
    main()
