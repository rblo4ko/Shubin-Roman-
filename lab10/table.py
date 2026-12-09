def row_sums(matrix):
    result = []

    for row in matrix:
        result.append(sum(row))

    return result


def column_sums(matrix):
    if len(matrix) == 0:
        return []

    result = []

    for column in range(len(matrix[0])):
        total = 0

        for row in range(len(matrix)):
            total += matrix[row][column]

        result.append(total)

    return result