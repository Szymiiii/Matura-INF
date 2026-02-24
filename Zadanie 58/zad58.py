import math

INPUT_FILENAME_S2 = "dane_systemy2.txt"
INPUT_FILENAME_S1 = "dane_systemy1.txt"
INPUT_FILENAME_S3 = "dane_systemy3.txt"
OUTPUT_FILENAME = "wyniki_systemy.txt"

def input_task(filename):
    file = open(filename)
    data = file.read().split("\n")
    data = [row.split() for row in data]
    data = [{"time": row[0], "temp": row[1]} for row in data]
    return data

def main_task():
    S1 = input_task(INPUT_FILENAME_S1)
    S2 = input_task(INPUT_FILENAME_S2)
    S3 = input_task(INPUT_FILENAME_S3)
    ans={
        "58.1":{
            "S1":task_1(S1, 2),
            "S2": task_1(S2, 4),
            "S3": task_1(S3, 8)},
        "58.2": task_2(S1,S2,S3),
        "58.3": task_3(S1,S2,S3),
        "58.4": task_4(S1, 2)

    }
    print(ans)


def to_bin(num):
    ans = ""
    negative = False
    if num<0:
        negative = True
        num = -num

    while num>0:
        ans += str(num%2)
        num //= 2
    if negative:
        ans+="-"

    return ans[::-1]

def to_dec(num,base):
    ans = 0
    negative = False
    if num[0]=="-":
        negative = True
        num = num[1:]

    for i in range(len(num)):
        ans += int(num[-(i+1)])*base**i

    if negative:
        ans = -ans
    return ans

def task_1(S,base):
    return to_bin(min([to_dec(reading["temp"],base) for reading in S]))

def task_2(S1,S2,S3):
    ans=0
    for i in range(len(S1)):
        clock = 12+24*i
        if to_dec(S1[i]["time"],2) != clock and to_dec(S2[i]["time"],4) != clock and to_dec(S3[i]["time"],8) != clock:
            ans+=1
    return ans

def task_3(S1,S2,S3):
    records1 = find_records(S1, 2)
    records2 = find_records(S2, 4)
    records3 = find_records(S3, 8)
    ans = 0
    for i in range(len(records1)):
        if records1[i] or records2[i] or records3[i]:
           ans+=1
    return ans

def find_records(S,base):
    max_record = -9999999999
    records = [False]*len(S)
    for i in range(len(S)):
        if to_dec(S[i]["temp"],base)>max_record:
            max_record = to_dec(S[i]["temp"],base)
            records[i]=True
    return records

def task_4(S1,base):
    S1_dec = [to_dec(temp["temp"], 2) for temp in S1]
    tempjumpmax = -9999999999
    for i in range(1,len(S1)+1):
        for j in range(i+1,len(S1)+1):
            Rij = (S1_dec[i-1]-S1_dec[j-1])**2
            jump = math.ceil(Rij / abs(i-j))
            tempjumpmax = max(tempjumpmax,jump)
    return tempjumpmax


main_task()
# 0   1  2  3  4
#-1  -2 -3 -4 -5