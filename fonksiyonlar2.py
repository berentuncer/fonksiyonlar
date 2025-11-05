from colorama import Back,Fore
def topla(sayi1 , sayi2):
    global sonuc
    sonuc=sayi1+sayi2
    return sonuc
def cikar(sayi1 , sayi2):
    global sonuc
    sonuc=sayi1-sayi2
    return sonuc
def carp(sayi1 , sayi2):
    global sonuc
    sonuc=sayi1*sayi2
    return sonuc
def bol(sayi1 , sayi2):
    global sonuc
    sonuc=sayi1/sayi2
    return sonuc

sayi1=int(input("1. Sayıyı Giriniz"))
sayi2=int(input("2. Sayıyı Giriniz"))
islem=input("""MENÜ
*/*/*/*/*/*/*/*/*/*/*/*/*/*/*/*/*/*/*/*/*/*/*
1-TOPLA
2-ÇIKAR
3-ÇARP
4-BÖL
*/*/*/*/*/*/*/*/*/*/*/*/*/*/*/*/*/*/*/*/*/*/*""")

if islem=="1":
    topla(sayi1,sayi2)
    print(Back.CYAN,Fore.BLACK,sonuc)
elif islem=="2":
    cikar(sayi1,sayi2)
    print(Back.LIGHTMAGENTA_EX,Fore.BLACK,sonuc)
elif islem=="3":
    carp(sayi1,sayi2)
    print(Back.BLUE,Fore.BLACK,sonuc)
elif islem=="4":
    bol(sayi1,sayi2)
    print(Back.LIGHTGREEN_EX,Fore.BLACK,sonuc)