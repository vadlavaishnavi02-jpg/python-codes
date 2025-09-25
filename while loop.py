#while loop
counter=1
while counter <=5:
    print(f"counter is {counter}")
    counter+=1
print("Loop finished")

#sum of +ve integers 
number1= int(input("Enter the Number 1:"))
number2 = int(input("Enter the Number 2:"))
print("sum:", number1+number2)

#Even numbers
print("-----Even Numbers")
for i in range (2,20,2):
    print(i)
#countdown
print("--------countdown--------")
for i in range(1,10):
    print(i)
#Areas
print("-----Areas-----")
#Rectangle
length=int(input("Enter the value"))
breadth=int(input("Enter the value"))
print("Area of Rectangle: ", length*breadth)
#square
side_length= int(input("Enter the value"))
print("Areas of square :",(side_length) **2)
#circle
Radius=int(input("Enter the value"))
print("Areas of circle:",22/7*Radius **2)
#Electricity Bill
print("----Electricity Bill----")
units=int (input("Enter the units:"))
if units >=1 and units <= 100:
    print("Electricity Bill ", units*5)
elif units >=101 and units <= 200:
    print("Electricity Bill = ",units*7)
else:
    print("Electricity Bill =",units*10)