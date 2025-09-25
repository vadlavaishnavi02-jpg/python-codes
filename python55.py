num=int(input("Enter the value:"))
if num%2 == 0:
    print("Even")
else: 
    print("Odd")
if num%2 == 1:
    print("Odd")
else:
    print("Even")
#Assigning Grades
Marks = int(input("Enter The Marks: "))
if Marks > 90:
    grade="A"
elif Marks >80:
    grade="B"
elif Marks>70: 
    grade="C"
elif Marks >60:
    grade = "D"
else:
    grade="F"
print(f" A Marks of {Marks} gets a grade of {grade} ") #f = formatting string 
print(f"A Marks of " + str (Marks) + " gets a grade of "+".\n")

#calculator 
val1=int(input("Enter the val1:"))
val2=int(input("Enter the val2:"))
print("val1 + val2 =" , val1+val2)
print("val1 + val2 =" , val1-val2)
print("val1 + val2 =" , val1*val2)
print("val1 + val2 =" , val1/val2)

   