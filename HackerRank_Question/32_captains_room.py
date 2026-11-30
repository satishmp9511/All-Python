k = int(input())
    
room_list = list(map(int, input().split()))
    
room_set = set(room_list)
    
c_r = (sum(room_set) * k - sum(room_list)) // (k - 1)
    
print(c_r)
