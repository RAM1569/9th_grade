# x = int(input())
# i=1
# while i<=x:
#     y = int(input())
#     copiey=y
#     nrCif=0
#     while copiey:
#         nrCif=nrCif+1
#         copiey //=10
#     p=9
#     nrCif=nrCif-1
#     while nrCif:
#         p=p*10+9
#         nrCif=nrCif-1
#     ogl=0
#     cy=y
#     while cy:
#         ogl=ogl*10+cy%10
#         cy //= 10
#     if(ogl==p-y):
#         print(1)
#     else: 
#         print(0)
#     i=i+1
# x = int(input())
# i=1
# cont=0
# while i<=x:
#     contCif=0
#     y = int(input())
#     primaCif=y
#     while primaCif>9:
#         primaCif //=10
#     while y:
#         uc=y%10
#         if(uc==primaCif):
#             contCif=contCif+1
#         y //=10
#     if(contCif>=3):
#         cont=cont+1
#     i=i+1
# print(cont)
# x = int(input())
# y = int(input())
# nrCify=0
# nrCifx=0
# copiex=x
# copiey=y
# cont=0
# while copiey:
#     nrCify=nrCify+1
#     copiey //=10
# while copiex:
#     nrCifx=nrCifx+1
#     copiex //=10
# if(nrCifx!=nrCify):
#     print("NU")
# else:
#     while x:
#         if(x%10==y%10):
#             cont=cont+1
#         x//=10
#         y//=10
#     if(cont==0):
#         print("NU")
#     else:
#         print("DA",cont)
#urmatoarea
# smin=9999999
# smax=0
# while True:
#     x = int(input())
#     if(x==0):
#         break
#     s=0
#     cifMax=0
#     cifMin=0
#     copiex=x
#     while x:
#         uc=x%10
#         if cifMin>uc:
#             cifMin=uc
#         if cifMax<uc:
#             cifMax=uc
#         x //=10
#     s=cifMax+cifMin
#     if s<smin:
#         smin=s
#     if s>smax:
#         smax=s
# print(smin, smax)
#                       3662 PBinfo
# x = int(input())
# s=0
# while x:
#     uc=x%10
#     s=s+uc
#     x//=10
# nrCif=0
# while s:
#     nrCif=nrCif+1
#     s //= 10
# print(nrCif)
#                       871 PBinfo
# x = int(input())
# c1 = int(input())
# c2 = int(input())
# pz=1
# nou=0
# while x:
#     uc=x%10
#     if(uc==c1):
#         nou=c2*pz+nou
#     else:
#         nou=uc*pz+nou
#     pz=pz*10
#     x //= 10
# print(nou)
#                       3664 PBinfo
# n = int(input())
# nrWhile=0
# cifImp=0
# cifPar=0
# while n>nrWhile:
#     x = int(input())
#     while x:
#         uc=x%10
#         if(uc%2==0):
#             cifPar=cifPar+1
#         else: 
#             cifImp=cifImp+1
#         x //= 10
#     nrWhile=nrWhile+1
# print(cifPar, cifImp)
#                       1613 PBinfo
# x = int(input())
# n1=0
# n2=0
# pzp=1
# pzi=1
# nou=0
# noui=0
# while x:
#     uc=x%10
#     if(uc%2==0):
#         nou=pzp*uc+nou
#         pzp=pzp*10
#     if(uc%2==1):
#         noui=pzi*uc+noui
#         pzi=pzi*10
#     x //=10
# if(noui>nou):
#     print(noui-nou)
# else:
#     print(nou-noui)
#                       127
# n = int(input())
# nrWhile=0
# s=0
# while n>nrWhile:
#     x = int(input())
#     while x>9:
#         x//=10
#     s=s+x
#     nrWhile=nrWhile+1
# print(s)
#                       4018
# n,p,k = map(int,input().split())
# nrCif=0
# cn=n
# p2=10**k
# while cn:
#     nrCif=nrCif+1
#     cn //=10 
# p1=10**(nrCif-p)
# nou=0
# p3=p1//p2
# if(nrCif<p+k):
#     print("imposibil")
# else:
#     n2=n%p2
#     n1=n//(p1)
#     ogl1=0
#     ogl2=0
#     nrCifogl=0
#     while n1:
#         ogl1=ogl1*10+n1%10
#         n1 //= 10
#         nrCifogl=nrCifogl+1
#     p4=10 ** nrCifogl
#     nrCifogl2=0
#     while n2:
#         ogl2=ogl2*10+n2%10
#         n2 //=10
#         nrCifogl2=nrCifogl2+1
#     p5=10 ** nrCifogl2
#     nou=(ogl1*p4+(n//p2)%p3)*p5+ogl2
#     #adauga aici un inmultire pt 4100952 00 si apoi unu de inmultit urmatoarele si le aduni
#     print(nou)
#                           3251
# x = int(input())
# cont=0
# while x:
#     n = int(input())
#     pz=1
#     nou=0
#     ok=1
#     while n:
#         uc=n%10
#         if uc%2==0:
#             nou=pz*uc+nou
#             ok=0
#             pz=pz*10
#         n //= 10
#     if(ok==0):
#         copieNou=nou
#         ogl=0
#         while copieNou:
#             ogl=ogl*10+copieNou%10
#             copieNou //= 10
#         if(ogl==nou):
#             cont=cont+1
#     x=x-1
# print(cont)
#                   3933
# x = int(input())
# ok1=0
# ok2=0
# ok3=0
# while x:
#     uc=x%10
#     if(uc!=0 and uc!=1):
#         ok3=1
#         break
#     elif uc==0:
#         ok1=1
#     elif uc==1:
#         ok2=1
#     x //= 10
# if(ok3==1):
#     print("nu")
# elif ok1==1 and ok2==1:
#     print("da")
# else:
#     print("nu")
#                           4232
# x = int(input())
# nrCif=0
# cx=x
# while cx:
#     nrCif=nrCif+1
#     cx //= 10
# if(nrCif%2==0):
#     p1= 10 ** (nrCif/2)
#     p2= 10 ** (nrCif/2-1)
#     x1=0
#     x3=x//p1
#     x2=x%p1
#     ok=1
#     while x3:
#         x1=x1*10+x3%10
#         x3 //=10
#     while x1:
#         if x1%10+x2%10!=9:
#             ok=0
#         x1 //=10
#         x2 //=10
#     if(ok==1):
#         print("DA")
#     else:
#         print("NU")
# else:
#     print("NU")


