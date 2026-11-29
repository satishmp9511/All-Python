n=int(input())

s1=set(input().split(" "))

N=int(input())

s2=set(input().split(" "))

s=s1.symmetric_difference(s2)
#            or
s=s1^s2

print(len(s))
