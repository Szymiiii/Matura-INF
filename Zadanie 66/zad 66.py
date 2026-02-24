INPUT_FILENAME = "trojki.txt"
OUTPUT_FILENAME = "wyniki_trojki.txt"

def input_task():
    file = open(INPUT_FILENAME,"r")
    dane = file.read().split("\n")[:-1]
    dane = [list(map(int, linia.split())) for linia in dane]
    return dane

def main_task():
    trojki = input_task()
    ans = {
        "66.1": task_1(trojki),
        "66.2": task_2(trojki),
        "66.3": task_3(trojki),
        "66.4": task_4(trojki)
    }
    print(ans)
    print(trojki)
#sumdigit
def task_1(trojki):
    ans = []
    for trojka in trojki:
        if trojka[0] + trojka[1] == trojka[2]:
            ans.append(trojka)
    return ans

def czy_pierwsza(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True

def task_2(trojki):
    ans = []
    for trojka in trojki:
        if czy_pierwsza(trojka[0]) and czy_pierwsza(trojka[1]) is True and trojka[0]* trojka[1]==trojka[2]:
            ans.append(trojka)
    return ans

def is_trojkat(trojka):
    a = trojka[0]
    b = trojka[1]
    c = trojka[2]
    return a*a + b*b == c*c or a*a == b*b + c*c or b*b == c*c + a*a

def task_3(trojki):
    ans = []
    for i in range(1,len(trojki)):
        if is_trojkat(trojki[i-1]) and is_trojkat(trojki[i]):
            ans.append([trojki[i-1],trojki[i]])
    return ans

def tro(trojka):
    a = trojka[0]
    b = trojka[1]
    c = trojka[2]
    return a < b + c and b < c + a and c < b + a

def task_4(trojki):
    lst = [tro(trojka) for trojka in trojki]
    streak = 0
    max_streak = 0
    for val in lst:
        if val:
            streak+=1
            max_streak=max(max_streak,streak)
        else:
            streak=0
    return streak, max_streak, len([trojka for trojka in trojki if tro(trojka)])

main_task()