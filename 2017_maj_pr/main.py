INPUT_FILENAME = 'dane.txt'
OUTPUT_FILENAME = 'wyniki6.txt'
N = 200
M = 320

def input_task():
    file = open(INPUT_FILENAME,'r')
    dane = file.readlines()
    pixele = []
    for row in dane:
        pixele.append([int(pixel) for pixel in row.split()])
    return pixele

def task1(dane):
    max_jasn = 0
    min_jasn = 9999999
    for i in range(N):
        for j in range(M):
            max_jasn = max(dane[i][j],max_jasn)
            min_jasn = min(dane[i][j], min_jasn)
    return max_jasn,min_jasn

def task2(dane):
    symetric = 0
    for row in dane:
        if row != row[::-1]:
            symetric+=1
    return symetric

def task3(dane):
    ans = 0
    for i in range(N):
        for j in range(M):
            sasiad_kontrast = 0
            if j > 0 and abs(dane[i][j] - dane[i][j - 1]) > 128:
                sasiad_kontrast += 1
            if j < M - 1 and abs(dane[i][j] - dane[i][j + 1]) > 128:
                sasiad_kontrast += 1
            if i > 0 and abs(dane[i][j] - dane[i - 1][j]) > 128:
                sasiad_kontrast += 1
            if i < N - 1 and abs(dane[i][j] - dane[i + 1][j]) > 128:
                sasiad_kontrast += 1
            if sasiad_kontrast > 0:
                ans += 1
    return ans

def task4(dane):
    max_seria = 1
    for j in range(M):
        seria = 1
        for i in range(1, N):
            if dane[i][j] == dane[i - 1][j]:
                seria += 1
                if seria > max_seria:
                    max_seria = seria
            else:
                seria = 1
    return max_seria

def output_task(ans):
    file = open(OUTPUT_FILENAME,"w")
    file.write(f'najjasniejszy pixel: {ans["task1"][0]}, najciemniejszy pixel: {ans["task1"][1]}\n')
    file.write(f'najmniejsza liczba wierszy, ktore nalezy usunac: {ans["task2"]}\n')
    file.write(f'Kontrastujacych pixeli: {ans["task3"]}\n')
    file.write(f'Najdluzsza seria: {ans["task4"]}\n')

def main_task():
    dane = input_task()
    ans = {
        "task1": task1(dane),
        "task2": task2(dane),
        "task3": task3(dane),
        "task4": task4(dane)
    }
    output_task(ans)
    print(ans)

main_task()