#合同式計算の厳選
#p,a,bは32bitで表せる数の想定
import math
import sys
from random import randint
MOD=998244353

#間違ってないと思う、速くした。
#gcd(|a|,|b|) ただしa=0ならb,b=0ならaを出力する。
#wikiに載っているgcdの定義と同じ
def gcd(a,b) :
    a=abs(a)
    b=abs(b)
    while a>0 and b>0 :
        b%=a
        a,b=b,a
    return max(a,b)
def lcm(a,b) :
    return a*b//gcd(a,b)
def sign(x) :
    if x>0 :
        return 1
    elif x==0 :
        return 0
    else :
        return -1

#高速化したもの ax+by=gcd(|a|,|b|)　を解く,a,b!=0に注意!
#EFAを0に対応したもの,ちゃんと動くかはしらん→確認しました
def EFA2(a,b) :
    s=0
    u=abs(b)
    z=abs(a)
    x=max(min(1,a),-1)
    if b==0 :
        return (x,0)
    while z>0 :
        s=s-(u//z)*x
        u=u-(u//z)*z
        x,z,s,u=s,u,x,z
    return (s,(u-a*s)//b)
def Minverse(p,a) : #1/a
    return EFA2(a,p)[0]%p
def Mdivide(p,a,b) : #a/b
    return (a*Minverse(p,b))%p 
def Mpower(p,a,b) : #a**b
    m=p
    p = a
    answer = 1
    for i in range((b+1).bit_length()+1) :
    	if (b & (1 << i)) != 0:
    		answer = (answer * p) % m
    	p = (p * p) % m
    return answer
def baselist_p(n,p) : #10進数のnをp進数でリストにする
    list_n=[]
    while n :
        list_n.append(n%p)
        n=n//p
    return list_n
def make_divisors(n):
    lower_divisors , upper_divisors = [], []
    i = 1
    while i*i <= n:
        if n % i == 0:
            lower_divisors.append(i)
            if i != n // i:
                upper_divisors.append(n//i)
        i += 1
    return lower_divisors + upper_divisors[::-1]
#aCb計算パート
M=2000000
t=1
FP=[0 for i in range(M)] # i番目はi!%MOD
FI=[0 for i in range(M)] # i番目は(1/i!)%MOD
for i in range(1,M+1) :
    t=(t*i)%MOD
    FP[i-1]=t
FI[-1]=Minverse(MOD,FP[-1])
for i in range(M-2,-1,-1) :
    FI[i]=(FI[i+1]*(i+2))%MOD
FP=[1]+FP
FI=[1]+FI
#########
def Mcom(p,a,b) :
    return (((FP[a]*FI[a-b])%MOD)*FI[b])%MOD
#########

