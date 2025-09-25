#type conversion
print("list to tuple")
my_list=[1,2,3,4]
my_tuple=tuple(my_list)
print(my_tuple)
print(type(my_tuple))       

#tuple to list
print('tuple to list')
my_tuple=list(my_tuple)
print(my_list)
print(type(my_tuple))

#list to set 
print("list to set")
my_list=[1,2,2,3,3,4]
my_set=set(my_list)
print(my_set)
print(type(my_set))

#set to list
print("set to list")
my_set={"10,20,30"}
my_list=list(my_set)
print(my_list)
print(type(my_list))

#dictionary to list of keys 
print("dictionary to list of keys ")
student={'name':'john','age':20,'grade':'A'}
keys_list=list(student.values()) 
print(keys_list)

#dictionary to list of values
print("dictionary to list of values ")
student={'name':'john','age':20,'grade':'A'}
values_list=list(student.values())
print(values_list) 

#dictionary to list of items
print("dictionary to list items ")
student={'name':'john','age':20,'grade':'A'}
items_list=list(student.items())
print(items_list)