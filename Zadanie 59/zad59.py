from itertools import count

INPUT_FILENAME="liczby.txt"
OUTPUT_FILENAME="wyniki_liczb.txt"
def input_task():
    file=open(INPUT_FILENAME,"r")
    data = file.read().split()
    return [int(n) for n in data]

def main_task():
    liczby = input_task()
    print(liczby)
    ans={
        "59.1": task_1(liczby),
        "59.2": task_2(liczby),
        "59.3": task_3(liczby)
    }
    print(ans)
    output_task(ans)


def task_2(liczby):
    ans = 0
    for liczba in liczby:
        suma = int(str(liczba)) + int(str(liczba)[::-1])
        suma_str = str(suma)

        if suma_str == suma_str[::-1]:
            ans += 1
    return ans

def factor(n):
    factors = []
    I = 2
    while n != 1:
        if n%I != 0:
            I += 1
        else:
            factors.append(I)
            n //= I
    return factors

def fajna_liczba(n):
    factors = set(factor(n))
    return 2 not in factors and len(factors) == 3

def task_1(liczby):
    return len([n for n in liczby if fajna_liczba(n)])

def iloczyn_cyfr(n):
    iloczyn = 1
    for c in str(n):
        iloczyn *= int(c)
    return iloczyn

def moc_liczby(n):
    n = int(n)
    k = 0
    while n >= 10:
        n = iloczyn_cyfr(n)
        k += 1
    return k

def task_3(liczby):
    moce = {i: 0 for i in range(1, 9)}
    min_moc1 = 9999999999999999999999999
    max_moc1 = 0
    for liczba in liczby:
        k = moc_liczby(liczba)
        if 1 <= k <= 8:
            moce[k] += 1
        if k == 1:
            max_moc1 = max(max_moc1, int(liczba))
            min_moc1 =min(min_moc1, int(liczba))
    return moce,min_moc1,max_moc1

def output_task(ans):
    file=open(OUTPUT_FILENAME,"w")
    file.write(f"59.1: {ans['59.1']}\n")
    file.write(f"59.2: {ans['59.2']}\n")
    file.write(f"59.3: {ans['59.3']}")
    file.close()

main_task()