#integer of array
array = [10,20,30,40,50]
print("first element:", array[0])
print("last element",array[-1])

#elemt of index 2 to 5
array=[10,20,30,40,50,60,70]
print("elements from index 2 to 5:", array [2:6])

#using negative index
array=[10,20,30,40,50,60]
print("elements from index 2 to 5(using negative indices):", array [-5:-1])

#second element
array=[10,20,30,40,50,60]
print("every second element:", array[::2])

#slice the first four elements
array=[5,10,15,20,25,30,]
first_four=array[::4]
total= sum(first_four)
print(total)

#reversed array
arr=array.array('i',[1,2,3,4,5,6])
rev_arr=arr[::-1]
print("reversed array:",)
   