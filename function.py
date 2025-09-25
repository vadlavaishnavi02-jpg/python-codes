#multiplication
def mul_numbers(a,b):
    num1=int(input("enter the value of a:"))
    num2=int(input("enter the value of b:"))
    print(num1*num2)
    mul_numbers

#even or odd
def even_odd():
    num=int(input("enter the value:"))
    if num%2==0:
        print(f"{num} is even")
    else:
        print(f"{num} is odd")
even_odd()

#factorial
def fact():
    a=int(input("enter te value:"))
    num=1
    for i in range(1,a+1):
        num*=i
    print(f"the factorial of {i} is {num}")
fact()

#largest
def largest_of_3():
    a=int(input("enter the value of a:"))
    b=int(input("enter the value of b:"))
    c=int(input("enter the value of c:"))
    if a>b and a>c:
        print(f"{a} is greater than {b},{c}")
    elif c>a and c>b:
        print(f"{b} is greater than {a},{c} ")
    elif c>a and c>b:
        print(f"{c} is greater than {a},{b}")
    else:
        print("can't find out")
largest_of_3()

#reverse string
def reverse_string():
    s=input("enter the strings:")
    rev_s=s[::-1]
    print("reversed string:",rev_s) 
reverse_string() 

#number of vowels
def vowels():
    word=input("enter the word")
    vowels="aeiouAEIOU"
    count=0
    for char in word:
        if char in vowels:
            count+=1
    print(f"{word} has{count} vowels in it")
    vowels()




    
      