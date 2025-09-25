#divisible by 4 or 5
number=int(input("Enter the Number:"))
if number%4==0:
    if number%5==0:
        print("Number is Division!")
    else:
        print("Number is not Divisible by 5")
else:
     print("Number is not Divisible by 4")