# Adding two lists using map and lambda

n1 = [1 , 2, 3]
n2 = [4, 5, 6]
print( n1 + n2 ) #joins the two lists together

result = map(lambda x , y : x + y , n1 , n2)
print("Addition of the two lists : ", list(result)) #adds the two lists together

