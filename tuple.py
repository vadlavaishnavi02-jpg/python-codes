#slicing
fruits=('apple','banana','mango','grapes','orange')

#slice from index 1 to 3
print(fruits[1:3])

#slice from beginning upto index 3
print(fruits[:3])

#slice from index 2 to end
print(fruits[2:])

#step slicing
print(fruits[::2])

#reverse slicing 
print (fruits[::-1])


#coumt method
numbers=(1,2,3,2,1,1)
count_2=numbers.count(2)
print(count_2)

#index method
fruits=('apple','banana','mango','grapes','orange')
index_apple=fruits.index('apple')
print(index_apple)