from pathlib import Path
from tempfile import TemporaryDirectory
from files_lab import read_matrix
from main import selected_sum

with TemporaryDirectory() as directory:
    path = Path(directory) / "matrix.txt"
    path.write_text("1 2\n7 -1\n", encoding="utf-8")
    assert read_matrix(path) == [[7, -1]]
print("1. Проверка чтения пройдена")

def run_tests():
    with TemporaryDirectory() as directory:
        folder = Path(directory)

        path2 = folder / "matrix2.txt"
        with open(path2, "w", encoding="utf-8") as file:
            file.write("1 1\n0\n")
        assert read_matrix(path2) == [[0]]
        print("2. Проверка матрицы 1x1 пройдена")

        path3 = folder / "empty.txt"
        with open(path3, "w", encoding="utf-8") as file:
            file.write("")
        try:
            read_matrix(path3)
        except ValueError:
            pass
        else:
            assert False, "Ошибка не обнаружена"
        print("3. Проверка пустого файла пройдена")

        path4 = folder / "zero_rows.txt"
        with open(path4, "w", encoding="utf-8") as file:
            file.write("0 3\n")
        try:
            read_matrix(path4)
        except ValueError:
            pass
        else:
            assert False, "Ошибка не обнаружена"
        print("4. Проверка заголовка 0 3 пройдена")

        path5 = folder / "short_row.txt"
        with open(path5, "w", encoding="utf-8") as file:
            file.write("1 2\n1\n")
        try:
            read_matrix(path5)
        except ValueError as err:
            assert "2" in str(err), "Не указана строка 2"
        else:
            assert False, "Ошибка не обнаружена"
        print("5. Проверка неполной строки (строка 2) пройдена")

        path6 = folder / "bad_type.txt"
        with open(path6, "w", encoding="utf-8") as file:
            file.write("1 2\n1 x\n")
        try:
            read_matrix(path6)
        except ValueError as err:
            assert "2" in str(err), "Не указана строка 2"
        else:
            assert False, "Ошибка не обнаружена"
        print("6. Проверка нечисловой ячейки (строка 2) пройдена")

        path7 = folder / "extra_row.txt"
        with open(path7, "w", encoding="utf-8") as file:
            file.write("1 1\n5\n6\n")
        try:
            read_matrix(path7)
        except ValueError:
            pass
        else:
            assert False, "Ошибка не обнаружена"
        print("7. Проверка лишней строки пройдена")

        missing_path = folder / "no_such_file.txt"
        try:
            read_matrix(missing_path)
        except FileNotFoundError:
            pass
        else:
            assert False, "Ошибка не обнаружена"
        print("8. Проверка отсутствующего пути пройдена")

if __name__ == "__main__":
    run_tests()