from pathlib import Path

def read_matrix(path):
    with open(path, "r", encoding="utf-8") as file:
        lines = file.read().splitlines()

    if not lines:
        raise ValueError("Файл пуст")

    first_line = lines[0].split()
    if len(first_line) != 2:
        raise ValueError("Строка 1: нужно ровно два числа")

    try:
        rows = int(first_line[0])
        columns = int(first_line[1])
    except ValueError:
        raise ValueError("Строка 1: размеры должны быть целыми числами")

    if rows <= 0 or columns <= 0:
        raise ValueError("Строка 1: размеры должны быть больше нуля")

    if len(lines) != rows + 1:
        raise ValueError(f"Ожидалось строк данных {rows}, а получено {len(lines) - 1}")

    matrix = []
    for i in range(1, len(lines)):
        line_num = i + 1
        line = lines[i]

        if not line.strip():
            raise ValueError(f"Строка {line_num}: пустая строка")

        parts = line.split()
        if len(parts) != columns:
            raise ValueError(f"Строка {line_num}: нужно чисел {columns}, а получено {len(parts)}")

        row = []
        for item in parts:
            try:
                row.append(int(item))
            except ValueError:
                raise ValueError(f"Строка {line_num}: '{item}' не является числом")

        matrix.append(row)

    return matrix


def selected_sum(matrix):
    total = 0
    for row_idx in range(len(matrix)):
        if row_idx % 2 == 0:
            for value in matrix[row_idx]:
                total += value
    return total

if __name__ == "__main__":
    folder = Path(__file__).resolve().parent
    file_text = folder / "matrix.txt"

