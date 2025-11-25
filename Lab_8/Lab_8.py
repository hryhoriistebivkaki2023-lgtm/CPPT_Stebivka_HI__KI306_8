import os
import struct
import sys
import math

"""
Модуль для обчислення y = 1 / sin(x) з можливістю:
- читати X із текстового або бінарного файлу,
- записувати результат у текстовий та/або бінарний файл.
Автор: Stebivka
"""

EPS = 1e-12   


def write_res_txt(f_name, result):
    """
    Записує результат у текстовий файл.

    Args:
        f_name (str): Назва файлу для запису.
        result (float): Значення, яке потрібно записати.
    """
    with open(f_name, 'w', encoding='utf-8') as f:
        f.write(f"{result}\n")


def read_res_txt(f_name):
    """
    Зчитує результат із текстового файлу.

    Args:
        f_name (str): Назва файлу для читання.

    Returns:
        str: Прочитане значення з файлу.

    Raises:
        FileNotFoundError: Якщо файл не існує.
    """
    result = 0.0
    try:
        if os.path.exists(f_name):
            with open(f_name, 'r', encoding='utf-8') as f:
                result = f.read()
        else:
            raise FileNotFoundError(f"File {f_name} not found.")
    except FileNotFoundError as e:
        print(e)
        sys.exit(1)
    return result


def write_res_bin(f_name, result):
    """
    Записує результат у бінарний файл у форматі float32.

    Args:
        f_name (str): Назва файлу для запису.
        result (float): Значення, яке потрібно записати.
    """
    with open(f_name, 'wb') as f:
        f.write(struct.pack('f', result))


def read_res_bin(f_name):
    """
    Зчитує результат із бінарного файлу (float32).

    Args:
        f_name (str): Назва файлу.

    Returns:
        float: Значення, прочитане з файла.

    Raises:
        FileNotFoundError: Якщо файл не існує.
    """
    result = 0.0
    try:
        if os.path.exists(f_name):
            with open(f_name, 'rb') as f:
                result = struct.unpack('f', f.read())[0]
        else:
            raise FileNotFoundError(f"File {f_name} not found.")
    except FileNotFoundError as e:
        print(e)
        sys.exit(1)
    return result


def calculate(x):
    """
    Обчислює y = 1 / sin(x). 

    Args:
        x (float): Значення кута в градусах.

    Returns:
        float: Результат обчислення або NaN, якщо sin(x) дуже малий.
    """
    x_rad = math.pi / 180 * x
    denominator = math.sin(x_rad)

    if abs(denominator) < EPS:
        print("sin(x) = 0")
        return float('nan')

    return 1.0 / denominator


if __name__ == "__main__":
    """
    Основний блок запуску програми.
    Зчитує X, обчислює y=1/sin(x), записує та читає результат.
    """

    data = float(input("Enter data degrees: "))
    result = calculate(data)

    print(f"y = 1 / sin(x) Result is: {result}")

    write_res_txt("textRes.txt", result)
    write_res_bin("binRes.bin", result)

    print("Result from bin: {0}".format(read_res_bin("binRes.bin")))
    print("Result from txt: {0}".format(read_res_txt("textRes.txt")))
