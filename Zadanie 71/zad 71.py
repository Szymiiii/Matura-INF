import math
from math import floor

INPUT_FILENAME = 'funkcja.txt'
OUTPUT_FILENAME = 'wyniki_funkcja.txt'

def input_task():
    with open(INPUT_FILENAME, 'r') as file:
        dane = file.read().split("\n")
    dane = [row.split() for row in dane]
    #dane = [[float(row[0]),float(row[1]),float(row[2]),float(row[3])] for row in dane]
    dane = [[float(num) for num in row] for row in dane]
    return dane

def F(x, wspol):
    curr = wspol[math.floor(x)]
    return curr[0] + curr[1]*x + curr[2]*x**2 + curr[3]*x**3

def task_1(wspol):
    return round(F(1.5,wspol),5)

def main_task():
    wspol = input_task()

    ans = {
        '1': task_1(wspol),
    }

    print(ans)

main_task()
# task 2 szukanie maximum lokalnego w funkcji lewo prawo nim search
# task 3 to samo tylko szukamy miesjca zerowego