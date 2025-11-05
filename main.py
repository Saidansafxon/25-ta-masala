#6-misol
list1=[67,56,25,69,30,15]
def summa(list1)->int:
    sum(list1)
print(summa)
#7-misol
matn="djflksdjlfkjslkdjlkfjdkjflkdfkjdkfj"
def uzunlik(matn)->str:
    len(matn)
uzunlik
#8-misol
# son=5
# def faktorial(son)->int:
#     for qol in range(1:son:1)
#     list2=[i]
#     kopaytma=
#10-misol
list1=[67,34,56,12,39,80]
def juft(list1)->int:
    for qol in range(list1):
        if qol % 2==0:
        print(qol)
        else:
        print("")
#11
soz="olma"
teskari_soz=soz[::-1]
def sozlar(soz,teskari_soz)->str:
    if soz==teskari_soz:
        print("Palindrom soz")
    else:
        print("")
#12
son=6
import math as m
son1=int(input("Son kiriting: "))
def daraja(son,son1)->int:
    return m.pow(son,son1)
#13
ismlar=["saidakbar", "saidansaf", "behruz", "aziz", "islom"]
def ism(ismlar)->str:
    return ismlar.capitalaze()
ism
#14
list3=[56,78,25,90,19]
def eng_kattasi(list3)->int:
    return max(list3)
eng_kattasi
#15
list4=["olma","nok","olma","banan","kakos","kakos"]
def set1(list4)->str:
    return set=(list4)
set1
#17
list5=[56,32,14,94,60]
def ortacha(list5)->int:
    return sum(list5)/5
ortacha
#18
matn1="kjfhshek dfkjslkjdkf"
matn2="dkfhjkdsjh fsjhdkfjhdkjfh"
def birga(matn1,matn2)->str:
    return matn1+matn2
birga
#19
list6=[56,-32,14,-94,-60]
def musbat(list6)->int:
    for qol in range(min(list6),max(list6)):
    if qol>0:
        print(qol)
    else:
        print("")
#20
son=85
def yigindi(son)->int:
    onlik=int(son/(son/10))
    birlik=son-onlik
    return onlik+birlik
yigindi
#21
#22
list7=[6,78,23,16,30]
list8=[78,23,56,49,6]
def kesishma(list7, list8)->int:
    return list7.intersection(list8)
kesishma
#23
def tup(son)->int:
    if son <= 1:
        return "tub son emas"
    for i in range(2, int(son**0.5) + 1):
        if son % i == 0:
            return "tub son emas"
    return "tub son"

son = int(input("Biror bir son kiriting: "))
print(tup(son))
#24
list9=[78,43,78,13,27,90,27,80]
def unikal(list9)->int:
    for qol in range(list9):
        if list9.count(qol)==1:
            print(qol)
#25
baholar=int(input("Ozingizning baholaringizni kiriting 5 ballikda 10ta bahoni: "))
def ortacha(baholar)->int:
    list10=[baholar]
    return sum(list10)/10
ortacha