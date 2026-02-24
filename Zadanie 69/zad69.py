from itertools import count

INPUT_FILENAME = 'dane_geny.txt'
OUTPUT_FILENAME = 'wyniki_gen.txt'

def input_task():

    file = open(INPUT_FILENAME,'r')
    data = file.read().split()
    return data

def main_task():

    genotypy = input_task()
    ans = {
        "69.1": task_1(genotypy),
        "69.2": task_2(genotypy),
        "69.3": task_3(genotypy),
        "69.4": task_4(genotypy)
    }
    print(genotypy)
    print(ans)

def ilosc_gat(genotypy):

    ans = {}
    for genotyp in genotypy:
        dl = len(genotyp)
        ans[dl] = ans.get(dl,0)+1
    return ans

def task_1(genotypy):

    ans = ilosc_gat(genotypy)
    max_gen = max(ans.values())
    return len(ans), max_gen

def get_geny(genotyp):

    czy_koduje = False
    geny = []
    czesc_kodujaca = ""
    for i in range(1, len(genotyp)):
        if not czy_koduje and genotyp[i - 1] == "A" and genotyp[i] == "A":
            czy_koduje = True
            czesc_kodujaca += "A"
        if czy_koduje:
            czesc_kodujaca += genotyp[i]
            if genotyp[i - 1] == "B" and genotyp[i] == "B":
                geny.append(czesc_kodujaca)
                czy_koduje = False
                czesc_kodujaca = ""
    return geny

def task_2(genotypy):

    return len([genotyp for genotyp in genotypy if any(["BCDDC" in gen for gen in get_geny(genotyp)])])

def task_3(genotypy):

    max_il_gen = 0
    max_dl_gen = 0

    for genotyp in genotypy:
        geny = get_geny(genotyp)

        max_il_gen = max(len(geny), max_il_gen)

        for gen in geny:
            max_dl_gen = max(len(gen), max_dl_gen)

    return max_il_gen, max_dl_gen

def task_4(genotypy):

    ilosc_silnie_odpornych = 0
    ilosc_odpornych = 0
    for genotyp in genotypy:

        if genotyp == genotyp[::-1]:
            ilosc_silnie_odpornych += 1

        if get_geny(genotyp) == get_geny(genotyp[::-1]):
            ilosc_odpornych += 1

    return ilosc_silnie_odpornych, ilosc_odpornych

main_task()
