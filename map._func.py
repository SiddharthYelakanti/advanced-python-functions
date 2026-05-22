nums = [ 1 ,2 ,3 ,4 ,5]
def square(n):
    return n * n
res = map(square , nums)
print("Square of the numbers : ", list(res))