#insert at specific index
nums=('i',[1,2,3,4,5,6])
nums.insert(1,10)
print(nums)

nums.remove(10)
print(nums)

del nums(0)
print(nums)

print(len(nums))
print(sum(nums))
print(max(nums))
print(min(nums))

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
