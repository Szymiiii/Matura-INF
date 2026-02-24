INPUT_FILENAME = "ciagi.txt"
OUTPUT_FILENAME = "wyniki_ciagi.txt"

def input_file():
    file = open(INPUT_FILENAME,"r")
    data = file.read().split()
    return data

def main_task():
    ciągi = input_file()
    ciągi_parzyste = parzyste(ciągi)
    ans= {
        "63.1": task_1(ciągi),
        "63.2": task_2(ciągi),
        "63.3": task_3(ciągi)
    }
    output_task(ans)
    print(input_file())
    print(ans)

def parzyste(ciągi):
    parzyste=[]
    for ciąg in ciągi:
        if len(ciąg) %2 ==0:
            parzyste.append(ciąg)
    return parzyste

def task_1_old(ciągi_parzyste):
    ans = []
    for ciąg in ciągi_parzyste:
        half = len(ciąg) // 2
        if ciąg[:half] == ciąg[half:]:
            ans.append(ciąg)
    return ans

def task_1(ciągi):
    return [ciąg for ciąg in ciągi if len(ciąg)%2==0 and ciąg[:len(ciąg) // 2] == ciąg[len(ciąg) // 2:]]

def task_2(ciągi):
    ans = 0
    for ciąg in ciągi:
            if "11" in ciąg:
                ans+=0
            else:
                ans+=1
    return ans

def czy_pierwsza(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True


def czy_polpierwsza(n):
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            q = n // i
            if czy_pierwsza(i) and czy_pierwsza(q):
                return True
    return False

def todec(num):
    ans = 0
    for i in range(len(num)):
        ans += int(num[-(i + 1)]) * 2 ** i
    return ans

def task_3(ciągi):
    polpierwsze = []

    for ciąg in ciągi:
        liczba = todec(ciąg)
        if czy_polpierwsza(liczba):
            polpierwsze.append(liczba)

    if polpierwsze:
        ans = len(polpierwsze)
        ans_min = min(polpierwsze)
        ans_max = max(polpierwsze)
    else:
        ans = 0
        ans_min = None
        ans_max = None
    return ans,ans_max,ans_min

def output_task(ans):
    file=open(OUTPUT_FILENAME,"w")
    file.write("task 1\n")
    file.write(f"Wszytskie ciagi dwucykliczne: {ans["63.1"]}\n")
    file.write("task 2\n")
    file.write(f"Liczba ciagow:{ans["63.2"]}\n")
    file.write("task 3\n")
    file.write(f"ciagi z reprezentacja binarna liczb polpierwszych: {ans["63.3"][0]} najwieksza liczba polpierwsza :{ans["63.3"][1]} najmniejsza liczba polpierwsza :{ans["63.3"][2]}")
    file.close()

main_task()