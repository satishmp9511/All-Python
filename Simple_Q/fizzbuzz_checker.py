def ceak_number(number=0):
    int_num=int(number)
    last=None
    if number%3==0 and number%5==0:
        last="FizzBuzz"
    elif number%3==0:
        last="Fizz"
    elif number%5==0:
        last="Buzz"
    else:
        last=f"not found {number}"
    return last
