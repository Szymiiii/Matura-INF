import math

OUTPUT_FILE = "zadanie_zaslona.txt"

def F(x):
    return (x**4)/500 - (x**2)/200 - 3/250

def G(x):
    return -(x**3)/30 + x/20 + 1/6

LEWO = 2
PRAWO = 10
GORA = F(10)
DOL = G(10)

def Ptrap(a,b,h):
    return (a+b) / 2 * h

def task_1(dok):
    Pzaslona = 0
    delta = abs(LEWO - PRAWO)/dok
    I = LEWO
    while I < PRAWO:
        Pzaslona += Ptrap(abs(F(I)),abs(F(I + delta)), delta) + Ptrap(abs(G(I)), abs(G(I + delta)), delta)
        I += delta
    return round(Pzaslona,3)

def Pit(a,b):
    return math.sqrt((b[0] - a[0])**2 + (b[1] - a[1])**2)

def task_2(dok):
    Ozaslona = abs(GORA - DOL) + 2* abs(LEWO - PRAWO)
    delta = abs(LEWO - PRAWO)/dok
    I = LEWO
    while I < PRAWO:
        Ozaslona += Pit((I, F(I)), (I + delta, F(I + delta))) + Pit((I, G(I)), (I + delta, G(I + delta)))
        I += delta
    return math.ceil(Ozaslona)

def task_3(width):
    Dlpas = 0
    I = PRAWO - width
    while I >= LEWO:
        Dlpas += math.floor(abs(F(I)) + abs(G(I)))
        I -= width
    return Dlpas

def output_task(ans):
    file = open(OUTPUT_FILE,'w')
    file.write(f'Zadanie 1\n')
    file.write(f'Powierzchnia materialu, ktora zostanie pani Binarnej: {ans['1']}\n')
    file.write(f'Zadanie 2\n')
    file.write(f'Dlugosc tasmy, ktora musi kupic pani Binarna: {ans['2']}\n')
    file.write(f'Zadanie 3\n')
    file.write(f'Suma dlugosci pasow: {ans['3']}m')

def main_task():
    ans = {
        '1' : task_1(1000000),
        '2' : task_2(1000),
        '3' : task_3(0.25)
    }
    output_task(ans)
    print(ans)

main_task()