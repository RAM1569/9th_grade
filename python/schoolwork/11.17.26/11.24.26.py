# x = int(input())
# nou=0
# p=1
# while x:
#     uc=x%10
#     if(uc%2==0):
#         nou=uc*p+nou
#         p=p*10
#     x //= 10
# print(nou)
        
# x = int(input())
# nou=0
# p=1
# while x:
#     uc=x%10
#     if(uc!=0):
#         nou=uc*p+nou
#         p=p*10
#     x //= 10
# print(nou)
#                   8 
# x = int(input())
# y = int(input())
# nou=0
# p=1
# while x:
#     uc=x%10
#     if(uc<y):
#         nou=uc*p+nou
#         p=p*10
#     x //= 10
# print(nou)
#                   10
# x = int(input())
# y = int(input())
# z = int(input())
# nou=0
# p=1
# while x:
#     uc=x%10
#     if(uc<=y and uc>=z):
#         nou=uc*p+nou
#         p=p*10
#     x //= 10
# print(nou)
#                   11
# n = int(input())
# a = int(input())
# b = int(input())
# nou=0
# p=1
# while n:
#     uc=n%10
#     if(uc>=a and uc<=b):
#         nou=uc*p+nou
#         p=p*10
#     n // = 10
# print(nou)
#                   12
# x= int(input())
# copiex=x
# max=0
# nou=0
# p=1
# while copiex:
#     if copiex%10>max:
#         max=x%10
#     copiex //=10
# while x:
#     uc=x%10
#     if uc!=max:
#         nou=uc*p+nou
#         p=p*10
#     x //= 10
# print(nou)
#                   13
# x= int(input())
# copiex=x
# max=9
# nou=0
# p=1
# while copiex:
#     if copiex%10<max:
#         max=copiex%10
#     copiex //=10
# while x:
#     uc=x%10
#     if uc!=max:
#         nou=uc*p+nou
#         p=p*10
#     x //= 10
# print(nou)
#               14
# x= int(input())
# k= int(input())
# copiex=x
# p=1
# nrWhile=0
# while nrWhile<k:
#     p=p*10
#     nrWhile=nrWhile+1
# nuo=x//(p)*(p//10)+x%(p//10)
# print(nuo)
#               15
#
#               16
# x= int(input())
# nou=0
# p=1
# while x:
#     uc=x%10
#     if x%10%2==0:
#         nou=nou*10
#     else:
#         nou=nou*10+uc
#     p=p*10
#     x//=10
# ogl=0
# while nou:
#     ogl=ogl*10+nou%10
#     nou//=10
# print(ogl)
#               17
# x= int(input())
# x//=10
# copiex=x
# nrCif=0
# while x:
#     nrCif=nrCif+1
#     x//=10
# p=1
# nrWhile=0
# while nrCif>nrWhile:
#     p=p*10
#     nrWhile=nrWhile+1
# print(copiex%(p//10))
#               18
# x=int(input())
# copiex=x
# nrCif=0
# p=1
# while x:
#     nrCif=nrCif+1
#     p=p*10
#     x //= 10
# ogl=0
# cx=copiex
# while copiex:
#     ogl=ogl*10+copiex%10
#     copiex //=10
# nou=cx*p+ogl
# print(nou)
#               19
# n = int(input())
# copien=n
# nrCif=0
# nr=0
# while copien:
#     copien //=10
#     nrCif=nrCif+1
# while nrCif:
#     nr=nr*10+9
#     nrCif=nrCif-1
# print(nr-n)
#               20
# m=int(input())
# p=0
# ptr=1
# while n!=0:
#    cm=m%10
#    cn=n%10
#    p=cm*ptr+p
#    ptr=ptr*10
#    p=cn*ptr+p
#    ptr=ptr*10
#    n=n//10
#    m=m//10
# print(p)
#               21
# n=int(input())
# copie=n
# nrcfr=0
# while n!=0:
#    nrcfr=nrcfr+1
#    n=n//10
# m=0
# p=1
# poz=1
# while copie!=0:
#    c=copie%10
#    if nrcfr%2==1:
#        if poz!=nrcfr//2+1:
#            m=c*p+m
#            p=p*10
#    else:
#        if poz!=nrcfr//2+1 and poz!=nrcfr//2:
#            m=c*p+m
#               22
# n=int(input())
# a=0
# b=0
# pa=1
# pb=1
# while n!=0:
#    c=n%10
#    n=n//10
#    if c%3==0:
#        a=c*pa+a
#        pa=pa*10
#    else:
#        b=c*pb+b
#        pb=pb*10
# if a>b:
#    print(a-b)
# elif a<b:
#    print(b-a)
# else:
#    print(0)
#               23
#  n = int(input("n="))
# copien = n
# m = 0
# pz =1
# while n > 9:
#    n = n//10
# prima = n
# ultima = copien % 10
# while copien>0:
#    uc = copien % 10
#    copien = copien//10
#    if uc == ultima:
#        m = prima*pz+m
#        pz = pz*10
#    elif uc == prima:
#        m = ultima*pz+m
#        pz = pz*10
#    else:
#        m = uc*pz+m
#        pz = pz*10
# print(m)
#              24
# n = int(input("n="))
# m = 0
# pz = 1
# while n>0:
#    uc = n%10
#    n = n//10
#    pc = n%10
#    n = n//10
#    x = uc*10+pc
#    m = x*pz+m
#    pz = pz*100
# print(m)
#               4212-Pbinfo
# x= int(input())
# nou=0
# p=1
# if x==0:
#     print(1)
# else :
#     while x:
#         uc=x%10
#         if uc%2==0:
#             uc=uc+1
#         nou=uc*p+nou
#         p=p*10
#         x //= 10
#     print(nou)
#               3667-Pbinfo
# n = int(input("n = "))
# contor = 0
# for i in range(n):
#     x = int(input())
#     Cifmax = 0
#     while x > 0:
#         uc = x % 10
#         if uc > Cifmax:
#             Cifmax = uc
#         x //= 10  
#     if Cifmax % 2 == 1:
#         contor += 1    
# print(contor)
#               3620-Pbinfo
# n = int(input())
# k = int(input())
# ok=1
# while n:
#     uc=n%10
#     if uc>k:
#         ok=0
#     n//=10
# if ok==1:
#     print("DA")
# else:
#     print("NU")
#               2288
# x= int(input())
# Cifmax=0
# while x:
#     uc = x % 10
#     if uc > Cifmax and uc%2==1:
#         Cifmax = uc
#     x //= 10  
# if Cifmax!=0:
#     print(Cifmax)
# else:
#     print("nu exista")
