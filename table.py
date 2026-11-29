def row_sum(matrix):
    row_sum_list = []
    for row in matrix:
        row_sum = 0
        for number in row:
            row_sum += int(number)
        row_sum_list.append(row_sum)
        row_sum = 0
    return row_sum_list

def column_sums(matrix):
    column_sum_list = []
    column_sum = 0
    column_number = len(matrix[0])
    column_taken = 0
    while column_taken != column_number:
        for row in matrix:
            column_sum += row[column_taken]
        column_sum_list.append(column_sum)
        column_sum = 0
        column_taken += 1
    return column_sum_list

def diagonal_pattern(size):
    table = []
    for row in range(size):
        current_row = []
        for column in range(size):
            if row == column:
                current_row.append(0)
            elif row < column:
                current_row.append(1)
            else:  # row > column
                current_row.append(2)
        table.append(current_row)
    return table

# Вариант 12
def transform(matrix):
    result = []
    for row in matrix:
        current_row = []
        for number in row:
            if number % 2 == 0:
                current_row.append(number)        
            else:
                number += 1
                current_row.append(number)
        result.append(current_row)
    return result