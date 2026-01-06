from colorama import Back,Fore,Style
import fontstyle
def topla(sayi1,sayi2):
    global sonuc
    sonuc=sayi1+sayi2
    return sonuc

def cikar(sayi1,sayi2):
    global sonuc
    sonuc=sayi1-sayi2
    return sonuc

def carp(sayi1,sayi2):
    global sonuc
    sonuc=sayi1*sayi2
    return sonuc

def bol(sayi1,sayi2):
    global sonuc
    sonuc=sayi1/sayi2
    return sonuc

#ANA PROGRAM
text = fontstyle.apply(
    '1. sayı', 'bold/Italic/white/INVERSE/2UNDERLINE/CYAN_BG')
sayi1=int(input(text))
text2 = fontstyle.apply(
    '2. sayı', 'bold/Italic/white/INVERSE/2UNDERLINE/CYAN_BG')

sayi2=int(input(text2))

islem=input(Back.MAGENTA+Fore.LIGHTCYAN_EX+Style.BRIGHT+"""MENÜ
===========================
1)TOPLA                   =
2)ÇIKAR                   =
3)ÇARP                    =
4)BÖL                     =
===========================""")

if islem=="1":
    topla(sayi1,sayi2)
    print(Fore.RED,sonuc)
elif islem=="2":
    cikar(sayi1,sayi2)
    print(Fore.BLACK,sonuc)
elif islem==("3"):
    carp(sayi1,sayi2)
    print(Fore.GREEN,sonuc)
elif islem==("4"):
    bol(sayi1,sayi2)
    print(Fore.CYAN,sonuc)
else:
    print(Fore.RED,"geçerli bir işlem girin.")