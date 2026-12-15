def ceak_sum(my_list):
    even_sum=0
    odd_sum=0
    my_list=list(my_list)
    for i in my_list:
        if i==0:
            continue
        if i%2==0:
            even_sum+=i
        if i%2==1:
            odd_sum+=i
    return [even_sum,odd_sum]
