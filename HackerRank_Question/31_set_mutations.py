N=int(input())

s=set(map(int,input().split()))

n=int(input())

for i in range(0,n):
    c=input().split(" ")
    if c[0]=="intersection_update":
        s1=set(map(int,input().split()))
        s.intersection_update(s1)
        #        or
        #s&=c[1]
        
    elif c[0]=="update":
        s2=set(map(int,input().split()))
        s.update(s2)
        #        or
        #s|=c[1]
        
    elif c[0]=="symmetric_difference_update":
        s3=set(map(int,input().split()))
        s.symmetric_difference_update(s3)
        #        or
        #s^=c[1]
        
    elif c[0]=="difference_update":
        s4=set(map(int,input().split()))
        s.difference_update(s4)
        #        or
        #s-=c[1]

print(sum(s))
