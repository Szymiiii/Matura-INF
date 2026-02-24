from itertools import count

INPUT_FILENAME="dane_obrazki.txt"
OUTPUT_FILENAME="wyniki_obrazki.txt"

BLACK=1
WHITE=0

def input_task():
    file = open(INPUT_FILENAME)
    data = file.read().split("\n\n")
    ans=[]
    for raw_img in data:
        img={
            "main": [],
            "row": [],
            "column": []
        }
        raw_split = raw_img.split("\n")
        img["row"] = [int(char) for char in list(raw_split[-1])]
        img["column"] = [int(row[-1]) for row in raw_split[:-1]]
        img["main"] = [list(row[:-1]) for row in raw_split[:-1]]
        img["main"] = [[int(char) for char in row] for row in img["main"]]
        ans.append(img)
    return ans

def main_task():
    pictures = input_task()
    ans = {
        "64.1": task_1(pictures),
        "64.2": task_2(pictures),
        "64.3": task_3(pictures),
        "64.4": task_4(pictures)
    }
    print(ans)
    output_task(ans)

def count_black(picture):
    return sum([row.count(BLACK) for row in picture["main"]])

def task_1(pictures):
    ans_rev=0
    max_black=0
    for pic in pictures:
        if count_black(pic)>200:
            ans_rev += 1
        max_black = max(max_black, count_black(pic))
    return ans_rev,max_black

def is_rec(picture):
    img = picture["main"]
    l = len(img)
    img_list= [[row[i] for row in img] for i in range(l)]
    return img[:l//2] == img[l//2:] and img_list[:l//2] == img_list[l//2:]

def task_2(pictures):
    lst = [picture for picture in pictures if is_rec(picture)]
    return len(lst), lst[0]["main"]

def find_errors(picture):
    lst_row = [True for bit in picture["row"]]
    lst_col = [True for bit in picture["column"]]
    for i in range(len(picture["main"])):
        if sum(picture["main"][i])%2 != picture["column"][i]:
            lst_col[i]=False
        if sum([row[i] for row in picture["main"]])%2 != picture["row"][i]:
            lst_row[i] = False
    return lst_col,lst_row

def task_3(pictures):
    ans_naprawialne = 0
    ans_poprawne = 0
    ans_nienaprawialne = 0
    ans_naj = 0
    for picture in pictures:
        err_col,err_row = find_errors(picture)
        err_col = err_col.count(False)
        err_row = err_row.count(False)
        if err_col==0 and err_row==0:
            ans_poprawne+=1
        elif err_col<=1 and err_row<=1:
            ans_naprawialne+=1
        else:
            ans_nienaprawialne+=1
        ans_naj = max(ans_naj,err_row+err_col)

    return ans_naj,ans_nienaprawialne,ans_naprawialne,ans_poprawne

def is_naprawialny(picture):
    err_col, err_row = find_errors(picture)
    err_col = err_col.count(False)
    err_row = err_row.count(False)
    return err_col<=1 and err_row<=1 and err_col+err_row>0

def task_4(pictures):
    ans = []
    for i in range(len(pictures)):
        picture = pictures[i]
        err_col, err_row = find_errors(picture)
        err_col_count = err_col.count(False)
        err_row_count = err_row.count(False)
        if err_col_count <= 1 and err_row_count <= 1 and (err_col_count + err_row_count) > 0:
            if False in err_row and False in err_col:
                ans.append((i + 1, err_row.index(False) + 1, err_col.index(False) + 1))
            elif False in err_row:
                ans.append((i + 1, err_row.index(False) + 1, 21))
            elif False in err_col:
                ans.append((i + 1, 21, err_col.index(False) + 1))
    return ans

def format_img(picture):
    return "\n".join(["".join([str(bit) for bit in row]) for row in picture])

def output_task(ans):
    file = open(OUTPUT_FILENAME,'w')
    file.write(f'Zadanie 1\n')
    file.write(f'Ilosc rewersow: {ans['64.1'][0]}, najwieksza liczba pikseli czarnych wystepujacych w jednym obrazku: {ans['64.1'][1]}\n')
    file.write(f'Zadanie 2\n')
    file.write(f"Liczba obrazkow rekurencyjnych: {ans['64.2'][0]}, opis pierwszego obrazka:\n")
    file.write(f"{format_img(ans['64.2'][1])}\n")
    file.write(f'Zadanie 3\n')
    file.write(f'Liczba obrazkow poprawnych: {ans['64.3'][0]}, Liczba obrazkow naprawialnych: {ans['64.3'][1]}, Liczba obrazkow nienaprawialnych: {ans['64.3'][2]}, Liczbe blednych bitow parzystosci wystepujacych w jednym obrazku : {ans['64.3'][3]}\n')
    file.write(f'Zadanie 4\n')
    file.write(f'Numery obrazkow naprawialnych oraz odpowiadajace im wierz i koluma ktora nalezy zmienic:\n')
    for triple in ans['64.4']:
        file.write(f'{triple[0]} {triple[1]} {triple[2]}\n')
    file.close()

main_task()