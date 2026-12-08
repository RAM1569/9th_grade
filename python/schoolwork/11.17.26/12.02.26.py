#               4018
# n, p, k = map(int, input().split())
#
# nrCif = 0
# cn = n
# while cn:
#     nrCif += 1
#     cn //= 10
#
# if nrCif < p + k:
#     print("imposibil")
# else:
#     p1 = 10 ** (nrCif - p)
#     p2 = 10 ** k
#     p3 = p1 // p2
#
#     n1 = n // p1
#     mijloc = (n // p2) % p3
#     n2 = n % p2
#
#     ogl1 = 0
#     while n1:
#         ogl1 = ogl1 * 10 + n1 % 10
#         n1 //= 10
#
#     ogl2 = 0
#     while n2:
#         ogl2 = ogl2 * 10 + n2 % 10
#         n2 //= 10
#     nou = (ogl1 * p3 + mijloc) * p2 + ogl2
#     print(nou)
#                           2687
# n= int(input())
# cn=n
# x=0
# cx=x
# while n:
#     if cn==n:
#         n -= 1
#         continue
#
#     else:
#         if(cn==n+1):
#             n +=1
#         nrPre=cx%10
#         nr=cx
#         x = int(input())
#         cx=x
#         while x>9:
#             x //= 10
#         if nrPre%10==x:
#             print(nr,cx)
#         n -= 1
#       `               1410
# cx1=1
# cy1=1
# while cx1!=0 and cy1!=0:
#     x= int(input())
#     y= int(input())
#     cx=x
#     cy=y
#     cx1=x
#     cy1=y
#     ok=0
#     nrCifX=0
#     nrCifY=0
#     while x:
#         nrCifX += 1
#         x //=10
#     while y:
#         nrCifY += 1
#         y //= 10
#     px=10 ** (nrCifX)
#     py=10 ** (nrCifY)
#     xy=cx*py+cy
#     yx=cy*px+cx
#     xy1=xy
#     yx1=yx
#     oglx=0
#     ogly=0
#     while xy:
#         oglx = oglx*10 +xy%10
#         xy //= 10
#     while yx:
#         ogly = ogly*10 +yx%10
#         yx //= 10
#     if(oglx==xy1 or ogly==yx1):
#         ok +=1
# print(ok)
#                   361
x = 423234
max=x//100
cx=x
nrCif=0
pz=10
while cx:
    nrCif=nrCif+1
    cx //= 10
d=nrCif
while nrCif:
    nou=x//pz*(pz//10)+x%(pz//10)
    pz *= 10
    if nou>max:
        max=nou
    nrCif -= 1
print(max)