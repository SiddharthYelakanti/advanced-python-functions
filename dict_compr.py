# zip elements of two set
s1 = {2 ,3, 1}
s2 = {'b' , 'a' , 'c'}
s3 = zip(s1 , s2)
print(list(s3))

# Zip elements of two list
list1 = [10 , 20 , 30 , 40]
list2 = [100 , 200 , 300 , 400]

for x , y in zip(list1 , list2[::-1]):
    print(x , y)

# Zip elements of dictionary
stocks = ['reliance' , 'infsosys' , 'tcs']
prices = [2175 , 1127 , 2750]    
res = {stocks:prices for stocks , prices in zip(stocks , prices)}
print(dict(res))    