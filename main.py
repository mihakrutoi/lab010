from table import row_sum, column_sums
from pathlib import Path
from files_lab import read_matrix

def read_positive_integer():
    try:
        number = int(input("Введите целое положительное: "))
    except ValueError:
        print("Не целое число")
    else:
        if number > 0:
            print(number)
        else:
            print("Должно быть больше нуля")


def main():
    folder = Path(__file__).resolve().parent
    input_path = folder / "matrix.txt"
    output_path = folder / "report.txt"

    try:
        matrix = read_matrix(input_path)

        rows_sums = row_sum(matrix)
        columns_sums = column_sums(matrix)
        var_sums = selected_sum(matrix)

        rows_text = " ".join(str(x) for x in rows_sums)
        columns_text = " ".join(str(x) for x in columns_sums)
        report_content = (
            f"Суммы строк: {rows_text}\n"
            f"Суммы столбцов: {columns_text}\n"
            f"Результат варианта: {var_sums}\n"
        )

        with open(output_path, "w", encoding="utf-8") as file:
            file.write(report_content)
        print("Отчёт успешно сохранён в report.txt")

    except FileNotFoundError:
        print("Ошибка: файл matrix.txt не найден.")
    except UnicodeDecodeError:
        print("Ошибка: неверная кодировка файла (ожидается UTF-8).")
    except ValueError as err:
        print(f"Ошибка формата данных: {err}")
    except OSError as err:
        print(f"Ошибка файлового доступа: {err}")

def selected_sum(matrix):
    total = 0
    # Проходим по индексам строк: 0, 1, 2...
    for row_index in range(len(matrix)):
        # Проверяем, чётный ли индекс строки (0 считается чётным: 0 % 2 == 0)
        if row_index % 2 == 0:
            for value in matrix[row_index]:
                total += value
    return total

if __name__ == "__main__":
    main()