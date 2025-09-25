#first even numbers in list
num=[5,17,6,12,4,15,5,3,7]
for i in num:
    if i%2==0:
        print(f"found{i} is the first even number")
        break
    print("number:",i)
else:
    print("not found any even numumber")  

while True:
    user_input=input("Enter 'exit' to stop:")    
    if user_input=="exit":
        print("Exiting loop...")
        break
    print("You entered:",user_input) 

while True:
    user_input=input("Enter name:")  
    if user_input=="vaishu":
        print("close the name")   
        break
    print("enter name:",user_input)           

#continue 
for i in range(1,6):
    if i==3:
        print("skipping the number 3")
        continue
    print(i)

#skip the neative numbers 
num=[1,-3,4,6,-7]
for i in num:
    if i<0:
        print(f"skipping the{i}") 
        continue
    print(i)   

#skipping multiple of 3
num=[5,15,]
for i in num:
    if i%3==0:
        print(f"skipping{i} the multiple of 3")
        continue
    print(i)  

#pass
for i in range(1,4):
   if i==2:
       pass
       print("number:",i) 